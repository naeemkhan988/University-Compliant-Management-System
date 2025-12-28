#!/usr/bin/env python
"""
Seed MongoDB Atlas with initial test data
"""
import sys
from pymongo import MongoClient
from config import Config
from werkzeug.security import generate_password_hash
import datetime

def seed_database():
    """Initialize MongoDB with sample data"""
    try:
        # Connect to MongoDB
        print("Connecting to MongoDB Atlas...")
        client = MongoClient(Config.MONGO_URI, serverSelectionTimeoutMS=10000)
        client.admin.command('ping')
        print("✓ MongoDB connection successful!")
        
        db = client.get_default_database()
        
        # Clear existing data
        print("\nClearing existing data...")
        db.users.delete_many({})
        db.complaints.delete_many({})
        
        # Create admin user
        admin_user = {
            'email': 'admin@university.com',
            'password_hash': generate_password_hash('admin123'),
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
                'password_hash': generate_password_hash('student123'),
                'name': 'John Doe',
                'role': 'student',
                'department': 'Computer Science',
                'created_at': datetime.datetime.utcnow()
            },
            {
                'email': 'dept@university.com',
                'password_hash': generate_password_hash('dept123'),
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
                'user_id': str(result.inserted_ids[1]),
                'title': 'Poor Classroom Condition',
                'description': 'The classroom has broken chairs and insufficient lighting.',
                'department': 'Computer Science',
                'status': 'Pending',
                'priority': 'High',
                'created_at': datetime.datetime.utcnow(),
                'category': 'Infrastructure'
            },
            {
                'user_id': str(result.inserted_ids[1]),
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
        print(f"✓ Created {len(complaint_result.inserted_ids)} sample complaints")
        
        print("\n" + "="*50)
        print("DATABASE SEEDING SUCCESSFUL!")
        print("="*50)
        print("\nDefault Login Credentials:")
        print("  Email: admin@university.com")
        print("  Password: admin123")
        print("\nTest Student Account:")
        print("  Email: student1@university.com")
        print("  Password: student123")
        print("="*50 + "\n")
        
        return True
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        print("\nMake sure:")
        print("  1. MongoDB Atlas cluster is running")
        print("  2. Connection string is correct in .env")
        print("  3. IP address is whitelisted in MongoDB Atlas")
        return False

if __name__ == '__main__':
    success = seed_database()
    sys.exit(0 if success else 1)
