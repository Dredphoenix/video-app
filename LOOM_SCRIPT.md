# Loom Video Script (3-5 minutes)

## Introduction (30 seconds)
"Hi! I'm [Your Name], and I've built an API-first video streaming app using React Native and Flask. In this video, I'll walk you through the architecture, demonstrate the app, and explain my key decisions. Let's dive in!"

## Architecture Overview (60 seconds)
**Screen**: Show architecture diagram or draw on whiteboard

"The app follows a strict API-first architecture with three main components:

1. **React Native Frontend**: This is a thin client that only handles UI rendering, user input, and API calls. There's NO business logic here.

2. **Flask Backend**: This is where all the intelligence lives - authentication, authorization, data validation, and video management.

3. **MongoDB Database**: Stores user accounts and video metadata.

The key principle: The mobile app is completely dependent on the backend. Without the API, it's useless - which is exactly the point."

## JWT Authentication Flow (60 seconds)
**Screen**: Open code in VS Code, show app.py auth routes

"Let me show you how authentication works:

1. When a user signs up or logs in, the backend validates credentials and generates a JWT token using PyJWT.

2. This token is sent to the mobile app, which stores it securely in AsyncStorage.

3. For every subsequent API request, the frontend includes this token in the Authorization header as a Bearer token.

4. The backend has a @token_required decorator that validates the token, checks expiry, and extracts the user information.

If the token is invalid or expired, the user is automatically logged out.

This is a stateless authentication system, which means we don't need session storage on the server - perfect for scalability."

## Video URL Abstraction (60 seconds)
**Screen**: Show VideoPlayerScreen.js and app.py video routes

"Here's the most important architectural decision: YouTube URLs are NEVER exposed to the mobile app.

Instead of sending something like 'youtube.com/watch?v=abc123', the backend:

1. Stores the YouTube video ID in MongoDB
2. When requested, generates an embed-safe URL
3. Creates a signed playback token that's valid for 2 hours
4. Returns both to the client

The mobile app uses a WebView to display the embedded video. The raw YouTube URL is hidden in the embed format, and the playback token ensures only authorized users can access it.

This gives us flexibility - we could switch to Vimeo, Wistia, or a custom video CDN without changing a single line of frontend code."

## Live Demo (60 seconds)
**Screen**: Show app running in simulator

"Let me demonstrate the app:

1. **Signup**: I'll create a new account - name, email, password. Notice the app is calling the /auth/signup endpoint.

2. **Dashboard**: After login, we see 2 video tiles. These are fetched from the backend via the /dashboard endpoint. There's no hardcoded data here.

3. **Video Player**: When I click a video, the app calls /video/{id}/stream to get the playback URL and token. The video plays in a WebView, but you can't see the raw YouTube URL.

4. **Settings**: I can view my profile and logout, which clears the JWT and navigates back to login.

Everything is API-driven."

## AI Usage & Manual Fixes (45 seconds)
**Screen**: Split screen - show code with comments

"I used AI to help with:
- Boilerplate code generation
- React Navigation setup
- JWT implementation patterns
- UI component styling

But AI made several mistakes that I fixed manually:

1. **Wrong AsyncStorage import** - AI used the old import path, I updated to the new package
2. **Missing JWT algorithm** - AI forgot to specify algorithms=['HS256'] in jwt.decode
3. **Navigation method** - AI used a deprecated navigation reset method
4. **ObjectId serialization** - AI didn't handle MongoDB ObjectId to string conversion
5. **WebView implementation** - AI suggested react-native-video, but WebView is better for embedded YouTube

These fixes show understanding of the libraries and best practices."

## Closing (15 seconds)
"That's the complete system! API-first architecture, JWT authentication, secure video streaming, and clean separation of concerns. All the requirements are met, with some bonus features like signed playback tokens. Thanks for watching!"

---

## Tips for Recording

1. **Keep it concise**: Stick to 3-5 minutes
2. **Show, don't just tell**: Demonstrate the app running
3. **Highlight architecture**: Use diagrams or code walkthrough
4. **Be confident**: You understand the code - show it!
5. **Explain decisions**: Why this approach? What are the tradeoffs?
6. **Mention AI honestly**: What helped, what you fixed
7. **Test before recording**: Make sure everything works
8. **Use good audio**: Clear microphone
9. **Clean screen**: Close unnecessary tabs/apps
10. **Practice once**: Do a dry run to time yourself

## Screen Recording Checklist

- [ ] VS Code with code open
- [ ] Architecture diagram ready
- [ ] Backend running (Flask server)
- [ ] Frontend running (Expo)
- [ ] MongoDB running
- [ ] Database seeded with videos
- [ ] Test account ready (or show signup)
- [ ] Simulator/emulator running
- [ ] Close distracting tabs
- [ ] Hide sensitive info (if any)
- [ ] Good lighting for camera
- [ ] Test audio levels

## Tools for Recording

- Loom (recommended for this assignment)
- OBS Studio
- QuickTime (Mac)
- Windows Game Bar (PC)
- Zoom (record meeting)

Good luck! 🚀
