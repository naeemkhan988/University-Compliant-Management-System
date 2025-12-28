#!/usr/bin/env python
"""
MongoDB Atlas Diagnostic Tool
Check what's wrong with your connection
"""
from pymongo import MongoClient
from pymongo.errors import OperationFailure, ServerSelectionTimeoutError
import sys

def check_connection():
    """Diagnose MongoDB connection issues"""
    
    uri = "mongodb+srv://ucms-nm:ucms1122@ucms.ecegmet.mongodb.net/ucms_uop?retryWrites=true&w=majority"
    
    print("\n" + "="*60)
    print("MongoDB Atlas Diagnostic Tool")
    print("="*60)
    
    print(f"\nConnection String: {uri[:50]}...")
    
    print("\n[1/3] Testing TCP Connection...")
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        print("    ✓ TCP Connection successful")
    except ServerSelectionTimeoutError as e:
        print(f"    ✗ Cannot connect to MongoDB:")
        print(f"       {str(e)[:100]}")
        print("\n    SOLUTIONS:")
        print("    1. Check cluster is running (green status)")
        print("    2. Add your IP to Network Access")
        print("    3. Check internet connection")
        return False
    except Exception as e:
        print(f"    ✗ Connection error: {str(e)[:100]}")
        return False
    
    print("\n[2/3] Testing Authentication...")
    try:
        client.admin.command('ping')
        print("    ✓ Authentication successful")
    except OperationFailure as e:
        print(f"    ✗ Authentication failed: {str(e)}")
        print("\n    SOLUTIONS:")
        print("    1. Verify username: ucms-nm")
        print("    2. Verify password: ucms1122")
        print("    3. Check Database Access in MongoDB Atlas")
        print("    4. If password has special chars, URL encode them")
        return False
    except Exception as e:
        print(f"    ✗ Error: {str(e)[:100]}")
        return False
    
    print("\n[3/3] Testing Database Access...")
    try:
        db = client.get_default_database()
        db.test.insert_one({'test': 'data'})
        db.test.delete_one({'test': 'data'})
        print("    ✓ Database access successful")
    except Exception as e:
        print(f"    ✗ Database error: {str(e)[:100]}")
        return False
    
    print("\n" + "="*60)
    print("✓ ALL TESTS PASSED - MongoDB is ready!")
    print("="*60 + "\n")
    return True

if __name__ == '__main__':
    success = check_connection()
    sys.exit(0 if success else 1)
