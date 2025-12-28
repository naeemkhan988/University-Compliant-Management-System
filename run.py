#!/usr/bin/env python
"""
Startup script for UCMS - checks all dependencies and starts the app
"""

import os
import sys
from pathlib import Path

print("="*60)
print("🚀 AI University Complaint Management System - Startup")
print("="*60)

# Check Python version
print(f"\n✓ Python {sys.version.split()[0]}")

# Check if .env file exists
env_file = Path('.env')
if not env_file.exists():
    print("\n⚠️  .env file not found!")
    print("   Creating from .env.example...")
    example_file = Path('.env.example')
    if example_file.exists():
        env_file.write_text(example_file.read_text())
        print("   ✓ Created .env file")
    else:
        print("   ❌ .env.example not found either!")
        print("\n   Please create a .env file with:")
        print("   SECRET_KEY=your-secret-key")
        print("   MONGO_URI=mongodb://localhost:27017/ucms_uop")
        sys.exit(1)

# Check dependencies
print("\n✓ Checking dependencies...")
try:
    import flask
    print("  ✓ Flask")
    import pymongo
    print("  ✓ PyMongo")
    import flask_login
    print("  ✓ Flask-Login")
    import wtforms
    print("  ✓ WTForms")
    import sklearn
    print("  ✓ Scikit-learn")
    print("\n✅ All dependencies installed!")
except ImportError as e:
    print(f"\n❌ Missing dependency: {e}")
    print("   Run: pip install -r requirements.txt")
    sys.exit(1)

# Check if classifier model exists
if not Path('classifier.joblib').exists():
    print("\n⚠️  classifier.joblib not found!")
    print("   Training model...")
    os.system('python train_model.py')

print("\n✓ Launching application...")
print("   URL: http://localhost:5000")
print("="*60)

# Import and run Flask app
try:
    from app import app, socketio
    socketio.run(app, debug=True, host='127.0.0.1', port=5000)
except Exception as e:
    print(f"\n❌ Error starting app: {e}")
    print("\nCommon issues:")
    print("  1. MongoDB not running - Start MongoDB service")
    print("  2. Port 5000 in use - Change port in this script")
    print("  3. Missing .env - Create from .env.example")
    sys.exit(1)
