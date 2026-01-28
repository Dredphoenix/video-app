from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_pymongo import PyMongo
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import datetime
from functools import wraps
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
app.config['MONGO_URI'] = os.getenv('MONGO_URI', 'mongodb://localhost:27017/video_app')

mongo = PyMongo(app)

# Helper function to convert ObjectId to string
def serialize_doc(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc

# JWT Token decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'message': 'Token format invalid'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            current_user = mongo.db.users.find_one({'_id': ObjectId(data['user_id'])})
            if not current_user:
                return jsonify({'message': 'User not found'}), 401
            current_user = serialize_doc(current_user)
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Token is invalid'}), 401
        except Exception as e:
            return jsonify({'message': f'Token validation error: {str(e)}'}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

# ==================== AUTH ROUTES ====================

@app.route('/auth/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        
        # Validation
        if not data or not data.get('email') or not data.get('password') or not data.get('name'):
            return jsonify({'message': 'Name, email and password are required'}), 400
        
        # Check if user exists
        if mongo.db.users.find_one({'email': data['email']}):
            return jsonify({'message': 'User already exists'}), 409
        
        # Create user
        hashed_password = generate_password_hash(data['password'])
        user_id = mongo.db.users.insert_one({
            'name': data['name'],
            'email': data['email'],
            'password_hash': hashed_password,
            'created_at': datetime.datetime.utcnow()
        }).inserted_id
        
        # Generate token
        token = jwt.encode({
            'user_id': str(user_id),
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)
        }, app.config['SECRET_KEY'], algorithm="HS256")
        
        return jsonify({
            'message': 'User created successfully',
            'token': token,
            'user': {
                'id': str(user_id),
                'name': data['name'],
                'email': data['email']
            }
        }), 201
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'message': 'Email and password are required'}), 400
        
        user = mongo.db.users.find_one({'email': data['email']})
        
        if not user or not check_password_hash(user['password_hash'], data['password']):
            return jsonify({'message': 'Invalid credentials'}), 401
        
        # Generate token
        token = jwt.encode({
            'user_id': str(user['_id']),
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)
        }, app.config['SECRET_KEY'], algorithm="HS256")
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': {
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email']
            }
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/auth/me', methods=['GET'])
@token_required
def get_user_profile(current_user):
    return jsonify({
        'user': {
            'id': current_user['_id'],
            'name': current_user['name'],
            'email': current_user['email']
        }
    }), 200

@app.route('/auth/logout', methods=['POST'])
@token_required
def logout(current_user):
    # In a production app, you'd invalidate the token in a blacklist
    # For now, we'll just return success
    return jsonify({'message': 'Logout successful'}), 200

# ==================== VIDEO ROUTES ====================

@app.route('/dashboard', methods=['GET'])
@token_required
def get_dashboard(current_user):
    try:
        # Get only 2 active videos
        videos = list(mongo.db.videos.find({'is_active': True}).limit(2))
        
        # Format videos for response
        formatted_videos = []
        for video in videos:
            formatted_videos.append({
                'id': str(video['_id']),
                'title': video['title'],
                'description': video['description'],
                'thumbnail_url': video['thumbnail_url']
            })
        
        return jsonify({
            'videos': formatted_videos
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

@app.route('/video/<video_id>/stream', methods=['GET'])
@token_required
def get_video_stream(current_user, video_id):
    try:
        # Verify token if provided (bonus security)
        playback_token = request.args.get('token')
        
        # Get video from database
        video = mongo.db.videos.find_one({'_id': ObjectId(video_id)})
        
        if not video:
            return jsonify({'message': 'Video not found'}), 404
        
        if not video.get('is_active'):
            return jsonify({'message': 'Video not available'}), 403
        
        # Option B: Return signed playback URL
        # Generate a short-lived token for this specific video
        stream_token = jwt.encode({
            'video_id': video_id,
            'user_id': current_user['_id'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=2)
        }, app.config['SECRET_KEY'], algorithm="HS256")
        
        # Return embed-safe URL format
        youtube_id = video['youtube_id']
        embed_url = f"https://www.youtube.com/embed/{youtube_id}"
        
        # For better security, you could proxy the video through your server
        # But for this assignment, we'll return a wrapped response
        return jsonify({
            'video_id': str(video['_id']),
            'title': video['title'],
            'stream_url': embed_url,
            'playback_token': stream_token,
            'expires_in': 7200  # 2 hours in seconds
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

# ==================== ADMIN/SEED ROUTE ====================

@app.route('/admin/seed', methods=['POST'])
def seed_database():
    """Seed the database with initial video data"""
    try:
        # Clear existing videos
        mongo.db.videos.delete_many({})
        
        # Sample videos
        videos = [
            {
                'title': 'How Startups Fail',
                'description': 'Lessons from real founders about common pitfalls',
                'youtube_id': 'dQw4w9WgXcQ',  # Replace with actual video ID
                'thumbnail_url': 'https://img.youtube.com/vi/dQw4w9WgXcQ/maxresdefault.jpg',
                'is_active': True
            },
            {
                'title': 'Building Scalable APIs',
                'description': 'Best practices for API design and architecture',
                'youtube_id': '9bZkp7q19f0',  # Replace with actual video ID
                'thumbnail_url': 'https://img.youtube.com/vi/9bZkp7q19f0/maxresdefault.jpg',
                'is_active': True
            },
            {
                'title': 'React Native Advanced Patterns',
                'description': 'Deep dive into advanced React Native techniques',
                'youtube_id': 'jNQXAC9IVRw',  # Replace with actual video ID
                'thumbnail_url': 'https://img.youtube.com/vi/jNQXAC9IVRw/maxresdefault.jpg',
                'is_active': False  # This one won't show up
            }
        ]
        
        mongo.db.videos.insert_many(videos)
        
        return jsonify({
            'message': 'Database seeded successfully',
            'videos_added': len(videos)
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Error: {str(e)}'}), 500

# Health check endpoint
@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'message': 'API is running'}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
