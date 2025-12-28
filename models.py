"""
Hybrid Models - Works with MongoDB Atlas OR SQLite Fallback
Automatically uses SQLite if MongoDB connection fails
"""
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError, OperationFailure
import sqlite3
import datetime
import logging
import os
from werkzeug.security import generate_password_hash

logger = logging.getLogger(__name__)

# Try MongoDB first
MONGODB_AVAILABLE = False
db = None

try:
    from config import Config
    client = MongoClient(Config.MONGO_URI, serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    db = client.get_default_database()
    MONGODB_AVAILABLE = True
    logger.info("✓ MongoDB Atlas connected!")
except (ServerSelectionTimeoutError, OperationFailure) as e:
    logger.warning(f"⚠ MongoDB failed: {str(e)[:50]}")
    logger.warning("→ Falling back to SQLite (local file-based database)")
    MONGODB_AVAILABLE = False

# SQLite Setup
SQLITE_DB = os.path.join(os.path.dirname(__file__), 'data', 'ucms.db')
os.makedirs(os.path.dirname(SQLITE_DB), exist_ok=True)

def init_sqlite():
    """Initialize SQLite database"""
    conn = sqlite3.connect(SQLITE_DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # Users table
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
    
    # Complaints table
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
    
    conn.commit()
    conn.close()

# Initialize SQLite
if not MONGODB_AVAILABLE:
    init_sqlite()
    logger.info("✓ SQLite database initialized!")

class User:
    @staticmethod
    def create(user_data):
        """Create a user"""
        if MONGODB_AVAILABLE:
            return db.users.insert_one(user_data)
        else:
            import uuid
            user_id = str(uuid.uuid4())
            user_data['id'] = user_id
            
            conn = sqlite3.connect(SQLITE_DB)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO users (id, email, password_hash, name, role, department)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                user_id,
                user_data.get('email'),
                user_data.get('password_hash'),
                user_data.get('name'),
                user_data.get('role', 'student'),
                user_data.get('department')
            ))
            conn.commit()
            conn.close()
            
            class Result:
                inserted_id = user_id
            return Result()

    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        if MONGODB_AVAILABLE:
            return db.users.find_one({'email': email})
        else:
            conn = sqlite3.connect(SQLITE_DB)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
            user = cursor.fetchone()
            conn.close()
            return dict(user) if user else None

    @staticmethod
    def find_by_id(user_id):
        """Find user by ID - handles both ObjectId and UUID formats"""
        if MONGODB_AVAILABLE:
            from bson.objectid import ObjectId
            from bson.errors import InvalidId
            try:
                # Try as ObjectId first
                return db.users.find_one({'_id': ObjectId(user_id)})
            except InvalidId:
                # If not a valid ObjectId, try as string (for compatibility)
                user = db.users.find_one({'_id': user_id})
                if not user:
                    # Also check by email if stored as email reference
                    user = db.users.find_one({'email': user_id})
                return user
        else:
            conn = sqlite3.connect(SQLITE_DB)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
            user = cursor.fetchone()
            conn.close()
            return dict(user) if user else None

class Complaint:
    @staticmethod
    def create(complaint_data):
        """Create a complaint"""
        if MONGODB_AVAILABLE:
            complaint_data['created_at'] = datetime.datetime.utcnow()
            complaint_data['status'] = 'Pending'
            return db.complaints.insert_one(complaint_data)
        else:
            import uuid
            comp_id = str(uuid.uuid4())
            complaint_data['id'] = comp_id
            complaint_data['status'] = complaint_data.get('status', 'Pending')
            
            conn = sqlite3.connect(SQLITE_DB)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO complaints (id, user_id, title, description, department, status, priority, category)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                comp_id,
                complaint_data.get('user_id'),
                complaint_data.get('title') or complaint_data.get('description', '')[:50],
                complaint_data.get('description') or complaint_data.get('original_text', ''),
                complaint_data.get('department', ''),
                complaint_data.get('status', 'Pending'),
                complaint_data.get('priority', 'Medium'),
                complaint_data.get('category', 'General')
            ))
            conn.commit()
            conn.close()
            
            class Result:
                inserted_id = comp_id
            return Result()

    @staticmethod
    def find_by_user(user_id):
        """Find complaints by user"""
        if MONGODB_AVAILABLE:
            return list(db.complaints.find({'user_id': user_id}))
        else:
            conn = sqlite3.connect(SQLITE_DB)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM complaints WHERE user_id = ?', (user_id,))
            complaints = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return complaints

    @staticmethod
    def find_by_department(dept):
        """Find complaints by department"""
        if MONGODB_AVAILABLE:
            return list(db.complaints.find({'department': dept}))
        else:
            conn = sqlite3.connect(SQLITE_DB)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM complaints WHERE department = ?', (dept,))
            complaints = [dict(row) for row in cursor.fetchall()]
            conn.close()
            return complaints

    @staticmethod
    def update_status(comp_id, status):
        """Update complaint status"""
        if MONGODB_AVAILABLE:
            from bson.objectid import ObjectId
            return db.complaints.update_one({'_id': ObjectId(comp_id)}, {'$set': {'status': status}})
        else:
            conn = sqlite3.connect(SQLITE_DB)
            cursor = conn.cursor()
            cursor.execute('UPDATE complaints SET status = ? WHERE id = ?', (status, comp_id))
            conn.commit()
            conn.close()

    @staticmethod
    def analytics():
        """Get complaint analytics"""
        if MONGODB_AVAILABLE:
            return list(db.complaints.aggregate([
                {'$group': {
                    '_id': '$department',
                    'count': {'$sum': 1},
                    'resolved': {'$sum': {'$cond': [{'$eq': ['$status', 'Resolved']}, 1, 0]}}
                }}
            ]))
        else:
            conn = sqlite3.connect(SQLITE_DB)
            cursor = conn.cursor()
            cursor.execute('''
                SELECT department, COUNT(*) as count, 
                       SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END) as resolved
                FROM complaints
                GROUP BY department
            ''')
            stats = []
            for row in cursor.fetchall():
                stats.append({
                    '_id': row[0],
                    'count': row[1],
                    'resolved': row[2]
                })
            conn.close()
            return stats

print(f"\n{'='*50}")
print(f"Database Status: {'MongoDB Atlas' if MONGODB_AVAILABLE else 'SQLite'}")
print(f"{'='*50}\n")