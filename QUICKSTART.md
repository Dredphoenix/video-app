# Quick Start Guide

Get the app running in under 10 minutes!

## Prerequisites Check

```bash
# Check Python
python --version  # Should be 3.8+

# Check Node
node --version    # Should be 16+

# Check MongoDB
mongod --version  # Should be 4.4+
```

## Step 1: Clone and Setup Backend (3 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate     # Windows

# Install packages
pip install -r requirements.txt

# Setup environment
cp .env.example .env

# Edit .env file - at minimum, change SECRET_KEY
# Use a strong random key:
# python -c "import secrets; print(secrets.token_hex(32))"
```

## Step 2: Start MongoDB (1 minute)

```bash
# In a new terminal
mongod

# Or if using MongoDB Atlas:
# Just update MONGO_URI in .env with your connection string
```

## Step 3: Start Backend (1 minute)

```bash
# In backend directory with venv activated
python app.py

# You should see:
# * Running on http://0.0.0.0:5000
```

## Step 4: Seed Database (30 seconds)

```bash
# In a new terminal
'curl -X POST http://localhost:5000/admin/seed

# You should see:
# {"message": "Database seeded successfully", "videos_added": 3}
```

## Step 5: Setup Frontend (2 minutes)

```bash
# Navigate to frontend
cd frontend

# Install packages
npm install

# Setup environment
cp .env.example .env

# For iOS Simulator: keep API_BASE_URL as http://localhost:5000
# For Android Emulator: change to http://10.0.2.2:5000
# For Physical Device: change to http://YOUR_COMPUTER_IP:5000
```

## Step 6: Update API URL in Code (30 seconds)

```bash
# Open frontend/src/services/ApiService.js
# Line 4: const API_BASE_URL = 'http://localhost:5000';

# Change based on your setup:
# iOS Simulator: 'http://localhost:5000'
# Android Emulator: 'http://10.0.2.2:5000'
# Physical Device: 'http://192.168.1.XXX:5000' (your computer's IP)
```

## Step 7: Start Frontend (1 minute)

```bash
# In frontend directory
npx expo start

# Press:
# i - for iOS Simulator
# a - for Android Emulator
# Scan QR - for Physical Device
```

## Step 8: Test the App (2 minutes)

1. **Create Account**
   - Tap "Sign Up"
   - Enter: Name, Email, Password
   - Tap "Sign Up" button

2. **View Dashboard**
   - Should see 2 video tiles
   - Each with thumbnail, title, description

3. **Play Video**
   - Tap a video tile
   - Video should load and play
   - Shows secure playback info

4. **Check Settings**
   - Tap settings icon (⚙️)
   - See your profile info
   - Try logout

## Troubleshooting

### Can't connect to backend from app

**iOS Simulator:**
```javascript
// Use localhost
const API_BASE_URL = 'http://localhost:5000';
```

**Android Emulator:**
```javascript
// Use special IP for host machine
const API_BASE_URL = 'http://10.0.2.2:5000';
```

**Physical Device:**
```bash
# Find your computer's IP
# Mac/Linux:
ifconfig | grep "inet "
# Windows:
ipconfig

# Use that IP:
const API_BASE_URL = 'http://192.168.1.105:5000';  # Your IP here

# Make sure:
# 1. Phone and computer on same WiFi
# 2. Firewall allows port 5000
```

### MongoDB Connection Error
```bash
# Make sure MongoDB is running
mongod

# Or check if it's a system service
brew services start mongodb-community  # Mac
sudo systemctl start mongod            # Linux
```

### Module Not Found Errors
```bash
# Backend
cd backend
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules
npm install
```

### Port 5000 Already in Use
```bash
# Find and kill the process
# Mac/Linux:
lsof -ti:5000 | xargs kill -9

# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Expo Won't Start
```bash
# Clear cache
npx expo start -c

# Or reinstall expo
npm install -g expo-cli
```

## Verify Everything Works

### Backend Health Check
```bash
curl http://localhost:5000/health
# Should return: {"status": "healthy", "message": "API is running"}
```

### Test Login API
```bash
# Create test user
curl -X POST http://localhost:5000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","password":"test123"}'

# Should return token and user info
```

### Test Dashboard API
```bash
# Use token from signup/login
curl http://localhost:5000/dashboard \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Should return 2 videos
```

## Common Issues and Solutions

| Issue | Solution |
|-------|----------|
| "No module named flask" | Activate venv, then `pip install -r requirements.txt` |
| "Cannot connect to MongoDB" | Run `mongod` in a separate terminal |
| "JWT invalid" | Token expired, login again |
| "Network request failed" | Check API_BASE_URL matches your setup |
| "Expo won't load" | Try `npx expo start -c` to clear cache |
| "Video won't play" | Check internet connection, YouTube embed might be blocked |

## Next Steps

1. **Create your own user account**
2. **Test all features** (signup, login, videos, logout)
3. **Review the code** to understand the flow
4. **Read ARCHITECTURE.md** for design decisions
5. **Make modifications** if needed
6. **Record your Loom video** using LOOM_SCRIPT.md
7. **Submit** using the Google Form

## Need Help?

Check these files:
- `README.md` - Complete documentation
- `ARCHITECTURE.md` - Design decisions
- `LOOM_SCRIPT.md` - Video recording guide

## Success Indicators

✅ Backend returns 200 for /health
✅ Database has 2 active videos
✅ Signup creates user and returns token
✅ Login with created user works
✅ Dashboard shows 2 video tiles
✅ Clicking video opens player
✅ Video plays in WebView
✅ Settings shows user info
✅ Logout clears token and redirects

If all these work, you're ready to record and submit! 🎉
