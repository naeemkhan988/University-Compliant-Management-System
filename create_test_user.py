"""
Create a test user for the UCMS application.
"""
import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from werkzeug.security import generate_password_hash

# Load environment variables
load_dotenv()

uri = os.getenv('MONGO_URI')

print("="*60)
print("Creating Test User")
print("="*60)

try:
    client = MongoClient(uri, server_api=ServerApi('1'))
    db = client['ucms_uop']
    users = db['users']
    
    # Check if test user exists
    existing = users.find_one({'email': 'test@uop.edu.pk'})
    if existing:
        print("✓ Test user already exists!")
        print(f"  Email: test@uop.edu.pk")
        print(f"  Role: {existing.get('role')}")
    else:
        # Create test user
        test_user = {
            'email': 'test@uop.edu.pk',
            'password_hash': generate_password_hash('test123'),
            'name': 'Test Student',
            'role': 'student'
        }
        result = users.insert_one(test_user)
        print("✓ Test user created successfully!")
        print(f"  Email: test@uop.edu.pk")
        print(f"  Password: test123")
        print(f"  Role: student")
        print(f"  ID: {result.inserted_id}")
    
    # Also create an admin user
    admin_existing = users.find_one({'email': 'admin@uop.edu.pk'})
    if admin_existing:
        print("\n✓ Admin user already exists!")
        print(f"  Email: admin@uop.edu.pk")
    else:
        admin_user = {
            'email': 'admin@uop.edu.pk',
            'password_hash': generate_password_hash('admin123'),
            'name': 'Admin User',
            'role': 'admin'
        }
        users.insert_one(admin_user)
        print("\n✓ Admin user created!")
        print(f"  Email: admin@uop.edu.pk")
        print(f"  Password: admin123")
        print(f"  Role: admin")
    
    print("\n" + "="*60)
    print("You can now login with:")
    print("  Student: test@uop.edu.pk / test123")
    print("  Admin: admin@uop.edu.pk / admin123")
    print("="*60)
    
except Exception as e:
    print(f"Error: {e}")
