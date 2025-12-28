#!/usr/bin/env python
"""
Test login functionality
"""
import sqlite3
import os
from werkzeug.security import check_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'ucms.db')

def test_login():
    """Test login with test credentials"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    email = 'admin@university.com'
    password = 'admin123'
    
    print(f"\nTesting login for: {email}")
    print("="*60)
    
    # Get user
    cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()
    
    if not user:
        print(f"✗ User not found: {email}")
        conn.close()
        return False
    
    user_dict = dict(user)
    print(f"✓ User found: {user_dict['name']}")
    print(f"  ID: {user_dict['id']}")
    print(f"  Role: {user_dict['role']}")
    print(f"  Password hash exists: {'password_hash' in user_dict}")
    
    # Test password
    password_hash = user_dict.get('password_hash')
    if not password_hash:
        print("✗ No password hash found!")
        conn.close()
        return False
    
    is_valid = check_password_hash(password_hash, password)
    print(f"✓ Password check: {'VALID' if is_valid else 'INVALID'}")
    
    if is_valid:
        print("\n✅ LOGIN SUCCESSFUL!")
        print(f"   Email: {user_dict['email']}")
        print(f"   Name: {user_dict['name']}")
        print(f"   Role: {user_dict['role']}")
    else:
        print("\n✗ Password does not match")
    
    conn.close()
    return is_valid

if __name__ == '__main__':
    test_login()
