#!/usr/bin/env python
"""
Initialize MongoDB Atlas with test data
"""
import sys
from pymongo import MongoClient
from config import Config
from werkzeug.security import generate_password_hash
import datetime

def seed_mongodb():
    """Initialize MongoDB with sample data"""
    try:
        # Connect to MongoDB
        print("\n" + "="*60)
        print("Connecting to MongoDB Atlas...")
        print("="*60)
        
        client = MongoClient(Config.MONGO_URI, serverSelectionTimeoutMS=10000)
        client.admin.command('ping')
        print("✓ MongoDB connection successful!\n")
        
        db = client.get_default_database()
        
        # Clear existing data
        print("Clearing existing data...")
        db.users.delete_many({})
        db.complaints.delete_many({})
        print("✓ Cleared old data\n")
        
        # Create admin user
        admin_user = {
            'email': 'admin@university.com',
            'password': generate_password_hash('admin123'),
            'name': 'Admin User',
            'role': 'admin',
            'department': 'Administration',
            'created_at': datetime.datetime.utcnow()
        }
        
        # Create sample users
        users = [
            admin_user,
            {
                'email': 'student1@university.com',
                'password': generate_password_hash('student123'),
                'name': 'John Doe',
                'role': 'student',
                'department': 'Computer Science',
                'created_at': datetime.datetime.utcnow()
            },
            {
                'email': 'dept@university.com',
                'password': generate_password_hash('dept123'),
                'name': 'Department Head',
                'role': 'department',
                'department': 'Computer Science',
                'created_at': datetime.datetime.utcnow()
            }
        ]
        
        # Insert users
        result = db.users.insert_many(users)
        print(f"✓ Created {len(result.inserted_ids)} users")
        
        # Create sample complaints
        complaints = [
            {
                'user_id': result.inserted_ids[1],
                'title': 'Poor Classroom Condition',
                'description': 'The classroom has broken chairs and insufficient lighting.',
                'department': 'Computer Science',
                'status': 'Pending',
                'priority': 'High',
                'created_at': datetime.datetime.utcnow(),
                'category': 'Infrastructure'
            },
            {
                'user_id': result.inserted_ids[1],
                'title': 'Late Assignment Submission',
                'description': 'Request for extension on assignment due to personal reasons.',
                'department': 'Computer Science',
                'status': 'Resolved',
                'priority': 'Medium',
                'created_at': datetime.datetime.utcnow(),
                'category': 'Academic'
            }
        ]
        
        # Insert complaints
        complaint_result = db.complaints.insert_many(complaints)
        print(f"✓ Created {len(complaint_result.inserted_ids)} sample complaints\n")
        
        print("="*60)
        print("✅ DATABASE INITIALIZATION SUCCESSFUL!")
        print("="*60)
        print("\n📝 Login Credentials:\n")
        print("  Admin Account:")
        print("    Email: admin@university.com")
        print("    Password: admin123\n")
        print("  Student Account:")
        print("    Email: student1@university.com")
        print("    Password: student123\n")
        print("  Department Account:")
        print("    Email: dept@university.com")
        print("    Password: dept123\n")
        print("="*60 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        print("\nTroubleshooting:")
        print("  1. Verify MongoDB Atlas cluster is running (green status)")
        print("  2. Check username: ucms-nm")
        print("  3. Check password: ucms1122")
        print("  4. Whitelist your IP in Network Access: 0.0.0.0/0")
        print("  5. Ensure database user 'ucms-nm' exists in Database Access")
        return False

if __name__ == '__main__':
    success = seed_mongodb()
    sys.exit(0 if success else 1)
