# Architecture Documentation

## System Design

### High-Level Architecture

```
┌─────────────────┐
│  React Native   │
│   (Thin Client) │
│                 │
│  - UI Rendering │
│  - API Calls    │
│  - JWT Storage  │
└────────┬────────┘
         │
         │ HTTPS/REST
         │
         ▼
┌─────────────────┐
│   Flask API     │
│  (Backend Logic)│
│                 │
│  - Auth Logic   │
│  - Video Logic  │
│  - JWT Validate │
└────────┬────────┘
         │
         ├──────────────┐
         │              │
         ▼              ▼
┌─────────────┐  ┌──────────────┐
│   MongoDB   │  │   YouTube    │
│             │  │  (Abstracted)│
│ - Users     │  │              │
│ - Videos    │  │ - Embed URLs │
└─────────────┘  └──────────────┘
```

## Design Principles

### 1. API-First Architecture

**Decision**: All business logic resides in the backend.

**Reasoning**:
- **Security**: Sensitive operations (auth, data validation) on server
- **Scalability**: Easy to add web client, desktop app
- **Maintainability**: Logic changes don't require app updates
- **Control**: Complete control over data flow

**Implementation**:
- Frontend makes API calls for every operation
- No hardcoded data or filtering logic in mobile app
- Backend performs all validation and processing

### 2. JWT Authentication

**Decision**: Use JWT (JSON Web Tokens) for stateless authentication.

**Reasoning**:
- **Stateless**: No session storage required on server
- **Scalable**: Works across distributed systems
- **Mobile-friendly**: Easy to store and transmit
- **Standard**: Industry-standard approach

**Implementation**:
```python
# Token generation
token = jwt.encode({
    'user_id': str(user_id),
    'exp': datetime.utcnow() + timedelta(days=7)
}, SECRET_KEY, algorithm="HS256")

# Token validation
@token_required decorator validates on every protected route
```

**Flow**:
1. User logs in with credentials
2. Server validates and generates JWT
3. Token sent to client and stored in AsyncStorage
4. Client includes token in Authorization header for all requests
5. Server validates token and extracts user info

### 3. Video URL Abstraction

**Decision**: Never expose YouTube URLs directly to the client.

**Reasoning**:
- **Flexibility**: Can change video provider without app changes
- **Security**: Prevent unauthorized sharing
- **Analytics**: Track video access server-side
- **Control**: Enable access control, premium content

**Implementation Options**:

#### Option A: Embed-Safe URLs (Current)
```python
# Backend returns embed URL
embed_url = f"https://www.youtube.com/embed/{youtube_id}"
return {'stream_url': embed_url}
```

#### Option B: Signed Playback Tokens (Bonus)
```python
# Generate video-specific token
stream_token = jwt.encode({
    'video_id': video_id,
    'user_id': current_user['_id'],
    'exp': datetime.utcnow() + timedelta(hours=2)
}, SECRET_KEY)

return {
    'stream_url': embed_url,
    'playback_token': stream_token,
    'expires_in': 7200
}
```

#### Option C: Server Proxy (Advanced)
```python
# Backend proxies video stream
@app.route('/video/<id>/proxy')
def proxy_video(id):
    # Fetch from YouTube, stream through server
    # Requires more bandwidth and processing
```

### 4. Separation of Concerns

**Frontend (React Native)**:
- UI rendering
- User input collection
- API communication
- Token storage
- Navigation

**Backend (Flask)**:
- Authentication/Authorization
- Data validation
- Business logic
- Database operations
- Third-party integrations

**Database (MongoDB)**:
- Data persistence
- User records
- Video metadata

## Security Considerations

### 1. Password Security
```python
# Hashing with Werkzeug
password_hash = generate_password_hash(password)
check_password_hash(stored_hash, provided_password)
```

### 2. JWT Security
- Strong secret key
- Token expiration (7 days)
- Secure storage (AsyncStorage)
- Bearer token format
- Algorithm specification (HS256)

### 3. API Security
- Token required for protected routes
- Input validation
- Error handling without information leakage
- CORS configuration

### 4. Video Security
- YouTube IDs stored server-side only
- Signed playback tokens
- Time-limited access
- User-specific authorization

## Data Flow

### Authentication Flow
```
User Input (Login)
    ↓
ApiService.login(email, password)
    ↓
POST /auth/login
    ↓
Backend validates credentials
    ↓
Generate JWT token
    ↓
Return {token, user}
    ↓
Store in AsyncStorage
    ↓
Navigate to Dashboard
```

### Video Playback Flow
```
User clicks video tile
    ↓
ApiService.getVideoStream(videoId)
    ↓
GET /video/{id}/stream + JWT
    ↓
Backend validates token
    ↓
Backend checks video availability
    ↓
Generate playback token
    ↓
Return {stream_url, playback_token}
    ↓
WebView loads embedded player
    ↓
Video plays
```

## Scalability Considerations

### Current Implementation
- Single Flask server
- MongoDB connection pooling
- JWT stateless auth

### Future Enhancements
1. **Load Balancing**: Multiple Flask instances behind load balancer
2. **Caching**: Redis for frequent queries (dashboard, user profiles)
3. **CDN**: Serve thumbnails from CDN
4. **Rate Limiting**: Prevent API abuse
5. **Refresh Tokens**: Longer sessions with token refresh
6. **Database Indexing**: Index frequently queried fields
7. **API Gateway**: Kong or AWS API Gateway
8. **Microservices**: Separate auth and video services

## Mobile-Specific Considerations

### Why React Native?
- Cross-platform (iOS + Android)
- JavaScript ecosystem
- Fast development
- Native performance
- Large community

### State Management
- No Redux/MobX needed for this scope
- useState for local state
- AsyncStorage for persistence
- API calls on-demand

### Navigation
- React Navigation (Native Stack)
- Stack-based navigation
- Auth flow separation
- Conditional rendering based on auth state

## Testing Strategy

### Backend Tests
```python
# Unit tests
- Test user registration
- Test login with valid/invalid credentials
- Test JWT generation and validation
- Test video retrieval
- Test authorization

# Integration tests
- Test complete auth flow
- Test complete video flow
- Test error handling
```

### Frontend Tests
```javascript
// Component tests
- Test login form submission
- Test navigation flows
- Test API error handling
- Test video player rendering

// Integration tests
- Test complete user journey
- Test offline behavior
- Test token expiry handling
```

## Performance Optimizations

### Backend
1. **Database Indexing**: Index email, video IDs
2. **Query Optimization**: Only fetch needed fields
3. **Caching**: Cache dashboard response
4. **Compression**: gzip responses

### Frontend
1. **Image Optimization**: Compress thumbnails
2. **Lazy Loading**: Load videos on scroll
3. **Memoization**: Memo expensive components
4. **Debouncing**: Debounce API calls

## Error Handling

### Backend
- Try-catch blocks for all operations
- Meaningful error messages
- Appropriate HTTP status codes
- Logging for debugging

### Frontend
- Try-catch for API calls
- User-friendly error alerts
- Graceful degradation
- Retry mechanisms

## Deployment Considerations

### Backend
```bash
# Production setup
- Use Gunicorn/uWSGI instead of Flask dev server
- Set up reverse proxy (Nginx)
- Configure SSL/TLS
- Environment variables for secrets
- Database connection pooling
- Logging and monitoring
```

### Frontend
```bash
# Production build
- expo build:android
- expo build:ios
- App Store/Play Store deployment
- OTA updates with Expo
```

### Infrastructure
- **Option 1**: Heroku (easy deployment)
- **Option 2**: AWS (EC2 + RDS + S3)
- **Option 3**: Docker containers
- **Option 4**: Serverless (AWS Lambda + API Gateway)

## Monitoring and Logging

### Backend Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"User {user_id} logged in")
logger.error(f"Database error: {str(e)}")
```

### Frontend Logging
```javascript
// Development
console.log('API Response:', data);

// Production
// Send to logging service (Sentry, LogRocket)
```

## Future Enhancements

1. **Refresh Tokens**: Implement refresh token flow
2. **Video Analytics**: Track watch time, completion rate
3. **Push Notifications**: Notify users of new content
4. **Offline Mode**: Cache videos for offline viewing
5. **Social Features**: Comments, likes, sharing
6. **Search**: Full-text search for videos
7. **Playlists**: User-created video collections
8. **Admin Panel**: Web dashboard for content management
9. **Payment Integration**: Premium content subscriptions
10. **Multi-language**: i18n support

## Conclusion

This architecture prioritizes:
- **Security**: Multiple layers of authentication and authorization
- **Scalability**: Stateless design, easy to scale horizontally
- **Maintainability**: Clear separation of concerns
- **Flexibility**: Easy to modify and extend
- **Performance**: Optimized for mobile constraints

The API-first approach ensures that the mobile app is truly a thin client, with all intelligence in the backend where it can be controlled, monitored, and updated without requiring app store updates.
