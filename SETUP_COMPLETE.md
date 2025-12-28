# University Complaint Management System - Complete Setup Guide

## Prerequisites
- Python 3.8+
- MongoDB (Local or Cloud)
- Redis (Optional, for Celery tasks)

---

## Step 1: Start MongoDB

### Option A: MongoDB Community Server (Recommended)
```bash
# Windows
# After installation, MongoDB runs as a Windows Service automatically
# Verify it's running:
netstat -ano | findstr :27017

# If not running, start it:
# Services > MongoDB > Start
```

### Option B: MongoDB Atlas (Cloud - Easiest)
1. Visit https://www.mongodb.com/cloud/atlas
2. Create free account
3. Create a cluster
4. Get connection string (mongodb+srv://...)
5. Create `.env` file:
```env
MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/ucms_uop
SECRET_KEY=your-secret-key
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Option C: Docker
```bash
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

---

## Step 2: Install Dependencies

```bash
cd "d:\Data Science\Real user project\AI University Complaint System\ucms_project"

# Create virtual environment (if not exists)
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install all requirements
pip install -r requirements.txt
```

---

## Step 3: Initialize Database

```bash
# Run seed script to create initial data
python seed_db.py
```

---

## Step 4: Run the Application

```bash
python app.py
```

The app will start on: **http://127.0.0.1:5000**

---

## Default Login Credentials
- **Email:** admin@university.com
- **Password:** admin123
- **Role:** Admin

---

## UI Improvements Made
✅ Modern gradient backgrounds (Purple & Blue)
✅ Smooth animations and transitions
✅ Enhanced card designs with shadows
✅ Better form styling with focus effects
✅ Improved color scheme and typography
✅ Responsive layouts
✅ Status badges and timeline UI

---

## Troubleshooting

### MongoDB Connection Error
```
pymongo.errors.ServerSelectionTimeoutError
```
**Solution:** Make sure MongoDB is running on localhost:27017 or update MONGO_URI in `.env`

### Port 5000 Already in Use
```bash
# Change port in app.py or run on different port:
python -c "from app import app; app.run(port=5001)"
```

### Missing Packages
```bash
pip install -r requirements.txt --upgrade
```

### Redis Not Found (Optional)
- Redis is optional for this version
- If Celery tasks fail, ensure Redis is running on localhost:6379
- Or install Redis: `docker run -d -p 6379:6379 redis:latest`

---

## Features
- ✅ User Authentication (Login/Register)
- ✅ Submit Complaints with AI Classification
- ✅ Real-time Notifications
- ✅ Department Dashboard
- ✅ Admin Management Panel
- ✅ Complaint Tracking
- ✅ Analytics & Reports
- ✅ Feedback System

---

## Support
For issues, check the error logs and ensure:
1. MongoDB is running
2. All dependencies installed
3. Correct MONGO_URI in config
4. Port 5000 is available
