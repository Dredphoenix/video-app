# Testing Checklist

Use this checklist to verify all features work before submission.

## Backend API Tests

### Health Check
- [ ] `curl http://localhost:5000/health` returns 200
- [ ] Response: `{"status": "healthy", "message": "API is running"}`

### Database Seeding
- [ ] `curl -X POST http://localhost:5000/admin/seed` returns 200
- [ ] Response shows videos_added: 3 (or 2 active videos)

### Signup
```bash
curl -X POST http://localhost:5000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@test.com","password":"test123"}'
```
- [ ] Returns 201 Created
- [ ] Response includes `token`
- [ ] Response includes `user` object with name and email
- [ ] Duplicate email returns 409 Conflict
- [ ] Missing fields returns 400 Bad Request

### Login
```bash
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","password":"test123"}'
```
- [ ] Returns 200 OK
- [ ] Response includes `token`
- [ ] Response includes `user` object
- [ ] Wrong password returns 401 Unauthorized
- [ ] Non-existent email returns 401 Unauthorized

### Get Profile
```bash
# Save token from login first
TOKEN="your_token_here"

curl http://localhost:5000/auth/me \
  -H "Authorization: Bearer $TOKEN"
```
- [ ] Returns 200 OK
- [ ] Response includes user info
- [ ] Missing token returns 401
- [ ] Invalid token returns 401

### Dashboard
```bash
curl http://localhost:5000/dashboard \
  -H "Authorization: Bearer $TOKEN"
```
- [ ] Returns 200 OK
- [ ] Response includes `videos` array
- [ ] Array has exactly 2 videos
- [ ] Each video has: id, title, description, thumbnail_url
- [ ] No YouTube URLs exposed in response

### Video Stream
```bash
curl http://localhost:5000/video/VIDEO_ID/stream \
  -H "Authorization: Bearer $TOKEN"
```
- [ ] Returns 200 OK
- [ ] Response includes stream_url
- [ ] Response includes playback_token
- [ ] Response includes expires_in
- [ ] Invalid video_id returns 404
- [ ] Missing token returns 401

### Logout
```bash
curl -X POST http://localhost:5000/auth/logout \
  -H "Authorization: Bearer $TOKEN"
```
- [ ] Returns 200 OK
- [ ] Response confirms logout

## Frontend App Tests

### Authentication Flow

#### Signup Screen
- [ ] Navigate to signup from login screen
- [ ] Enter name, email, password
- [ ] Tap "Sign Up" button
- [ ] Loading indicator appears
- [ ] Success: Navigates to Dashboard
- [ ] Failure: Shows error alert
- [ ] Empty fields: Shows validation error
- [ ] Duplicate email: Shows appropriate error

#### Login Screen
- [ ] Enter email and password
- [ ] Tap "Login" button
- [ ] Loading indicator appears
- [ ] Success: Navigates to Dashboard
- [ ] Failure: Shows error alert
- [ ] Wrong credentials: Shows "Invalid credentials"
- [ ] Empty fields: Shows validation error

#### Token Storage
- [ ] After login, token stored in AsyncStorage
- [ ] User name stored in AsyncStorage
- [ ] User email stored in AsyncStorage
- [ ] On app restart, user stays logged in

### Dashboard Screen

#### Layout
- [ ] Header shows "Featured Videos"
- [ ] Settings icon (⚙️) visible in header
- [ ] 2 video tiles displayed
- [ ] Each tile shows thumbnail image
- [ ] Each tile shows title
- [ ] Each tile shows description (truncated)
- [ ] Play button (▶️) visible on each tile

#### Functionality
- [ ] Tiles load from API (not hardcoded)
- [ ] Tapping settings icon opens Settings
- [ ] Tapping video tile opens Video Player
- [ ] Loading spinner shown while fetching
- [ ] Error message if API fails
- [ ] Pull to refresh works (if implemented)

### Video Player Screen

#### Layout
- [ ] Video loads in WebView
- [ ] Title displayed below video
- [ ] Secure playback info shown
- [ ] Back button navigates to Dashboard

#### Functionality
- [ ] Video plays automatically
- [ ] Can pause/play video
- [ ] Can seek through video
- [ ] Fullscreen mode works
- [ ] Video controls are accessible
- [ ] No raw YouTube URL visible
- [ ] Playback token info displayed

#### Security
- [ ] YouTube URL not exposed in code
- [ ] Only embed URL used
- [ ] Playback token received from backend
- [ ] Token expiry time shown

### Settings Screen

#### Layout
- [ ] User avatar with initial
- [ ] User name displayed
- [ ] User email displayed
- [ ] Menu items present
- [ ] Logout button visible
- [ ] App version shown

#### Functionality
- [ ] User info loaded from AsyncStorage
- [ ] Logout button tappable
- [ ] Logout confirmation dialog shown
- [ ] After logout: AsyncStorage cleared
- [ ] After logout: Navigates to Login
- [ ] Back button works

## Cross-Feature Tests

### Navigation
- [ ] Login → Dashboard works
- [ ] Dashboard → Video Player works
- [ ] Dashboard → Settings works
- [ ] Settings → Logout → Login works
- [ ] Video Player back button works
- [ ] Settings back button works

### State Management
- [ ] Login persists across app restarts
- [ ] Token included in all API requests
- [ ] Token format: "Bearer <token>"
- [ ] Expired token triggers logout
- [ ] Invalid token triggers logout

### Error Handling
- [ ] Network errors show user-friendly messages
- [ ] API errors show appropriate alerts
- [ ] 401 errors redirect to login
- [ ] 404 errors handled gracefully
- [ ] 500 errors show generic error message

### Performance
- [ ] App loads quickly (<3 seconds)
- [ ] Images load without blocking UI
- [ ] API calls don't freeze UI
- [ ] Smooth scrolling in Dashboard
- [ ] Video plays without long buffering

## Security Tests

### Authentication
- [ ] Passwords hashed in database
- [ ] JWT tokens expire after 7 days
- [ ] Invalid tokens rejected
- [ ] Expired tokens rejected
- [ ] Protected routes require authentication

### Video Security
- [ ] YouTube video IDs not in frontend code
- [ ] YouTube URLs abstracted by backend
- [ ] Playback tokens required for streams
- [ ] Playback tokens expire (2 hours)
- [ ] Can't access videos without authentication

### Data Security
- [ ] Passwords never stored in plain text
- [ ] Passwords never logged
- [ ] Tokens stored securely (AsyncStorage)
- [ ] API uses HTTPS in production
- [ ] No sensitive data in URLs

## Code Quality Tests

### Frontend (React Native)
- [ ] No business logic in components
- [ ] All API calls through ApiService
- [ ] No hardcoded data
- [ ] No direct YouTube URL references
- [ ] Proper error boundaries
- [ ] Loading states implemented
- [ ] Clean component structure

### Backend (Flask)
- [ ] All routes documented
- [ ] Error handling in all routes
- [ ] Input validation implemented
- [ ] JWT properly configured
- [ ] Database operations safe
- [ ] CORS configured
- [ ] Environment variables used

## Architecture Verification

### API-First Principle
- [ ] Frontend completely dependent on backend
- [ ] No filtering/sorting logic in frontend
- [ ] No data transformations in frontend
- [ ] No validation logic in frontend
- [ ] All business rules in backend

### Separation of Concerns
- [ ] Frontend: UI + API calls only
- [ ] Backend: Logic + data + auth
- [ ] Database: Persistence only
- [ ] Clear boundaries between layers

### Data Flow
- [ ] User actions → API calls → Backend processing → Response → UI update
- [ ] No shortcuts or direct data manipulation
- [ ] Consistent flow throughout app

## Documentation Tests

- [ ] README.md complete and accurate
- [ ] ARCHITECTURE.md explains decisions
- [ ] .env.example files present
- [ ] Setup instructions clear
- [ ] API endpoints documented
- [ ] Database schema documented

## Submission Checklist

### Code
- [ ] Both frontend and backend in same repo
- [ ] .gitignore properly configured
- [ ] No .env files committed
- [ ] No node_modules or venv committed
- [ ] Clean commit history
- [ ] Meaningful commit messages

### Documentation
- [ ] README.md in root
- [ ] .env.example in both folders
- [ ] Setup instructions complete
- [ ] Architecture decisions explained

### Loom Video (3-5 minutes)
- [ ] Architecture explanation
- [ ] JWT flow demonstration
- [ ] YouTube abstraction explanation
- [ ] Live app demonstration
- [ ] AI usage disclosure
- [ ] Manual fixes explained
- [ ] Clear audio and video
- [ ] Within time limit

### Final Submission
- [ ] GitHub repo URL ready
- [ ] Loom video URL ready
- [ ] All checklist items completed
- [ ] Ready to submit form

## Testing Notes

Record any issues found:

```
Issue 1: ____________________
Fix: ________________________

Issue 2: ____________________
Fix: ________________________

Issue 3: ____________________
Fix: ________________________
```

## Sign-Off

I have tested all features and confirm:

- [ ] All API endpoints work correctly
- [ ] All frontend screens function properly
- [ ] Authentication flow is complete
- [ ] Video abstraction is implemented
- [ ] Security requirements are met
- [ ] Code quality is satisfactory
- [ ] Documentation is complete
- [ ] Ready for submission

Tested by: __________________
Date: ______________________
