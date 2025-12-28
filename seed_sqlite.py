#!/usr/bin/env python
"""
Initialize SQLite database with test data
"""
import sqlite3
import os
from werkzeug.security import generate_password_hash
import uuid
import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'ucms.db')
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

def seed_sqlite():
    """Seed SQLite with test data"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("\n" + "="*60)
    print("Initializing SQLite Database")
    print("="*60)
    
    try:
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id TEXT PRIMARY KEY,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                name TEXT NOT NULL,
                role TEXT DEFAULT 'student',
                department TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS complaints (
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                department TEXT,
                status TEXT DEFAULT 'Pending',
                priority TEXT DEFAULT 'Medium',
                category TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')
        
        print("✓ Created tables")
        
        # Create admin user
        admin_id = str(uuid.uuid4())
        admin_password = generate_password_hash('admin123')
        
        # Create student user
        student_id = str(uuid.uuid4())
        student_password = generate_password_hash('student123')
        
        # Create department user
        dept_id = str(uuid.uuid4())
        dept_password = generate_password_hash('dept123')
        
        # Clear existing data
        cursor.execute('DELETE FROM complaints')
        cursor.execute('DELETE FROM users')
        print("✓ Cleared existing data")
        
        # Insert users
        users = [
            (admin_id, 'admin@university.com', admin_password, 'Admin User', 'admin', 'Administration'),
            (student_id, 'student1@university.com', student_password, 'John Doe', 'student', 'Computer Science'),
            (dept_id, 'dept@university.com', dept_password, 'Department Head', 'department', 'Computer Science'),
        ]
        
        for user in users:
            cursor.execute('''
                INSERT INTO users (id, email, password_hash, name, role, department)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', user)
        
        print(f"✓ Created {len(users)} users")
        
        # Insert sample complaints
        complaints = [
            (
                str(uuid.uuid4()),
                student_id,
                'Poor Classroom Condition',
                'The classroom has broken chairs and insufficient lighting.',
                'Computer Science',
                'Pending',
                'High',
                'Infrastructure'
            ),
            (
                str(uuid.uuid4()),
                student_id,
                'Late Assignment Submission',
                'Request for extension on assignment due to personal reasons.',
                'Computer Science',
                'Resolved',
                'Medium',
                'Academic'
            ),
        ]
        
        for complaint in complaints:
            cursor.execute('''
                INSERT INTO complaints (id, user_id, title, description, department, status, priority, category)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', complaint)
        
        print(f"✓ Created {len(complaints)} sample complaints")
        
        conn.commit()
        
        print("\n" + "="*60)
        print("DATABASE INITIALIZED SUCCESSFULLY!")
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
        print(f"✗ Error: {str(e)}")
        return False
    finally:
        conn.close()

if __name__ == '__main__':
    seed_sqlite()
