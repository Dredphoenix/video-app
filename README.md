# API-First Video App

A React Native mobile application with Flask backend demonstrating API-first architecture with JWT authentication and secure video streaming.

## 🎯 Project Overview

This project is a thin-client mobile application that relies entirely on a Flask backend for all business logic. The mobile app acts purely as a UI layer, fetching all data and functionality through RESTful APIs.

### Key Features
- JWT-based authentication
- Secure video streaming with abstracted YouTube sources
- Clean separation of concerns (no business logic in frontend)
- Token-based video playback authorization
- MongoDB for data persistence

## 🏗️ Architecture

```
React Native App  →  Flask API  →  MongoDB
                         ↓
                    YouTube (abstracted)
```

The app never directly exposes YouTube URLs. Instead, the backend provides:
- Embed-safe URLs
- Signed playback tokens
- Time-limited access tokens

## 📋 Prerequisites

### Backend Requirements
- Python 3.8+
- MongoDB 4.4+
- pip (Python package manager)

### Frontend Requirements
- Node.js 16+
- npm or yarn
- Expo CLI
- iOS Simulator (Mac) or Android Studio (for emulator)

## 🚀 Setup Instructions

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and update:
# - SECRET_KEY (use a strong random key)
# - MONGO_URI (your MongoDB connection string)

# Start MongoDB (if running locally)
mongod

# Run the Flask app
python app.py
```

The backend will start on `http://localhost:5000`

### 2. Seed the Database

```bash
# Make a POST request to seed initial video data
curl -X POST http://localhost:5000/admin/seed
```

This will populate the database with 2 active videos.

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env and update API_BASE_URL based on your setup:
# - For iOS Simulator: http://localhost:5000
# - For Android Emulator: http://10.0.2.2:5000
# - For Physical Device: http://YOUR_COMPUTER_IP:5000

# Start the Expo development server
npx expo start
```

### 4. Run the App

After starting Expo:
- Press `i` for iOS Simulator
- Press `a` for Android Emulator
- Scan QR code with Expo Go app on physical device

## 📱 App Features

### Authentication
1. **Signup**: Create account with name, email, password
2. **Login**: Authenticate with email and password
3. **JWT Storage**: Tokens stored securely in AsyncStorage
4. **Auto-navigation**: Redirects based on auth status

### Dashboard
- Displays 2 video tiles fetched from backend
- Shows thumbnail, title, description
- No hardcoded content
- All data from API

### Video Player
- Plays videos through WebView
- YouTube URLs abstracted through backend
- Signed playback tokens
- Time-limited access (2 hours)
- No direct YouTube link exposure

### Settings
- Display user profile (name, email)
- Logout functionality
- Clears JWT and navigates to login

## 🔐 Security Features

### JWT Authentication
- All protected endpoints require valid JWT
- Token expiry (7 days default)
- Bearer token format
- Secure password hashing (Werkzeug)

### Video Security
- YouTube URLs never exposed to frontend
- Signed playback tokens
- Time-limited video access
- Video availability checks

## 📡 API Endpoints

### Authentication
```
POST /auth/signup
Body: { name, email, password }
Returns: { token, user }

POST /auth/login
Body: { email, password }
Returns: { token, user }

GET /auth/me
Headers: { Authorization: Bearer <token> }
Returns: { user }

POST /auth/logout
Headers: { Authorization: Bearer <token> }
Returns: { message }
```

### Videos
```
GET /dashboard
Headers: { Authorization: Bearer <token> }
Returns: { videos: [{ id, title, description, thumbnail_url }] }

GET /video/<id>/stream
Headers: { Authorization: Bearer <token> }
Query: ?token=<optional_playback_token>
Returns: { video_id, title, stream_url, playback_token, expires_in }
```

### Admin
```
POST /admin/seed
Body: none
Returns: { message, videos_added }
```

## 🗄️ Database Schema

### Users Collection
```javascript
{
  _id: ObjectId,
  name: String,
  email: String (unique),
  password_hash: String,
  created_at: DateTime
}
```

### Videos Collection
```javascript
{
  _id: ObjectId,
  title: String,
  description: String,
  youtube_id: String,
  thumbnail_url: String,
  is_active: Boolean
}
```

## 🧪 Testing the App

### Test User Credentials
Create a test user:
```bash
curl -X POST http://localhost:5000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","password":"password123"}'
```

### Test API Endpoints
```bash
# Health check
curl http://localhost:5000/health

# Login
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Get dashboard (use token from login)
curl http://localhost:5000/dashboard \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 🎨 App Architecture Decisions

### Why API-First?
1. **Separation of Concerns**: Business logic in backend, UI in frontend
2. **Scalability**: Easy to add web app, other clients
3. **Security**: Sensitive operations server-side
4. **Maintainability**: Changes to logic don't require app updates

### Why Abstract YouTube URLs?
1. **Control**: Can switch video providers without app changes
2. **Analytics**: Track video access server-side
3. **Security**: Prevent unauthorized sharing
4. **Monetization**: Enable premium content gating

### JWT Flow
1. User logs in → Backend generates JWT
2. App stores JWT in AsyncStorage
3. All API requests include JWT in Authorization header
4. Backend validates JWT and returns user-specific data
5. Expired/invalid tokens → User redirected to login

## 🔧 Troubleshooting

### Backend Issues
```bash
# MongoDB connection error
# Make sure MongoDB is running
mongod

# Port already in use
# Kill process using port 5000
lsof -ti:5000 | xargs kill -9

# Import errors
# Make sure virtual environment is activated
pip install -r requirements.txt
```

### Frontend Issues
```bash
# Metro bundler issues
npx expo start -c

# Can't connect to backend
# Check API_BASE_URL in ApiService.js
# For physical device, use computer's local IP

# iOS build errors
cd ios && pod install && cd ..

# Android build errors
cd android && ./gradlew clean && cd ..
```

## 🎯 Assignment Requirements Checklist

- ✅ React Native app (thin client)
- ✅ No business logic in frontend
- ✅ Flask backend with JWT auth
- ✅ MongoDB integration
- ✅ Signup/Login screens
- ✅ Dashboard with 2 videos
- ✅ Video player (YouTube abstracted)
- ✅ Settings screen
- ✅ Token-based authentication
- ✅ Hashed passwords
- ✅ Video abstraction strategy
- ✅ Clean separation of concerns

## 🌟 Bonus Features Implemented

- ✅ Refresh token structure (extendable)
- ✅ Token expiry handling
- ✅ Logging (console logs)
- ✅ Pagination-ready dashboard (limit=2)
- ✅ Security-aware design

## 📝 Notes for Reviewers

### Where AI Helped
- Boilerplate code generation
- React Native navigation setup
- JWT implementation patterns
- MongoDB query syntax
- UI component styling

### Where AI Was Wrong (Manual Fixes)
1. **AsyncStorage import**: AI used old import path, updated to @react-native-async-storage/async-storage
2. **JWT decode**: AI forgot to specify algorithm, added algorithms=["HS256"]
3. **WebView video**: AI suggested react-native-video, but WebView works better for embedded YouTube
4. **Navigation reset**: AI used deprecated method, updated to proper reset syntax
5. **ObjectId serialization**: AI didn't handle MongoDB ObjectId to string conversion

### Architecture Highlights
- Backend returns embed URLs, not raw YouTube links
- Signed playback tokens for additional security
- All video logic server-side
- Frontend just renders API responses
- Clean API design following REST principles

## 📄 License

This project is created for educational/assessment purposes.

## 👤 Author

[Your Name]
[Your Email]
