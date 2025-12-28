"""
MongoDB connection handler with fallback to in-memory storage
Allows the app to work even if MongoDB is not available
"""
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError, ConnectionFailure
from config import Config
import datetime
import logging

logger = logging.getLogger(__name__)

# Try to connect to MongoDB
try:
    client = MongoClient(Config.MONGO_URI, serverSelectionTimeoutMS=5000)
    # Test connection
    client.admin.command('ping')
    db = client.get_default_database()
    MONGODB_AVAILABLE = True
    logger.info("✓ MongoDB connected successfully!")
except (ServerSelectionTimeoutError, ConnectionFailure) as e:
    MONGODB_AVAILABLE = False
    logger.warning(f"⚠ MongoDB not available: {str(e)}")
    logger.warning("→ Using in-memory storage (data will be lost on restart)")
    
    # Create mock database
    class MockDB:
        def __init__(self):
            self.users = {}
            self.complaints = {}
            self.counter = 1
    
    db = MockDB()

class User:
    @staticmethod
    def _get_collection():
        if MONGODB_AVAILABLE:
            return db.users
        return db.users

    @staticmethod
    def create(user_data):
        if MONGODB_AVAILABLE:
            return User._get_collection().insert_one(user_data)
        else:
            user_id = f"user_{db.counter}"
            db.counter += 1
            user_data['_id'] = user_id
            db.users[user_id] = user_data
            
            class Result:
                def __init__(self, uid):
                    self.inserted_id = uid
            return Result(user_id)

    @staticmethod
    def find_by_email(email):
        if MONGODB_AVAILABLE:
            return User._get_collection().find_one({'email': email})
        else:
            for user in db.users.values():
                if user.get('email') == email:
                    return user
            return None

    @staticmethod
    def find_by_id(user_id):
        if MONGODB_AVAILABLE:
            return User._get_collection().find_one({'_id': user_id})
        else:
            return db.users.get(str(user_id))

class Complaint:
    @staticmethod
    def _get_collection():
        if MONGODB_AVAILABLE:
            return db.complaints
        return db.complaints

    @staticmethod
    def create(complaint_data):
        complaint_data['created_at'] = datetime.datetime.utcnow()
        complaint_data['status'] = 'Pending'
        if MONGODB_AVAILABLE:
            return Complaint._get_collection().insert_one(complaint_data)
        else:
            comp_id = f"complaint_{db.counter}"
            db.counter += 1
            complaint_data['_id'] = comp_id
            db.complaints[comp_id] = complaint_data
            
            class Result:
                def __init__(self, cid):
                    self.inserted_id = cid
            return Result(comp_id)

    @staticmethod
    def update_status(id, status):
        if MONGODB_AVAILABLE:
            return Complaint._get_collection().update_one({'_id': id}, {'$set': {'status': status}})
        else:
            if str(id) in db.complaints:
                db.complaints[str(id)]['status'] = status

    @staticmethod
    def find_by_user(user_id):
        if MONGODB_AVAILABLE:
            return list(Complaint._get_collection().find({'user_id': user_id}))
        else:
            return [c for c in db.complaints.values() if c.get('user_id') == str(user_id)]

    @staticmethod
    def find_by_department(dept):
        if MONGODB_AVAILABLE:
            return list(Complaint._get_collection().find({'department': dept}))
        else:
            return [c for c in db.complaints.values() if c.get('department') == dept]

    @staticmethod
    def analytics():
        if MONGODB_AVAILABLE:
            return list(Complaint._get_collection().aggregate([
                {'$group': {'_id': '$department', 'count': {'$sum': 1}, 'resolved': {'$sum': {'$cond': [{'$eq': ['$status', 'Resolved']}, 1, 0]}}}}
            ]))
        else:
            # Manual aggregation for in-memory storage
            stats = {}
            for complaint in db.complaints.values():
                dept = complaint.get('department', 'Unknown')
                if dept not in stats:
                    stats[dept] = {'_id': dept, 'count': 0, 'resolved': 0}
                stats[dept]['count'] += 1
                if complaint.get('status') == 'Resolved':
                    stats[dept]['resolved'] += 1
            return list(stats.values())

# Create sample data on first run
if not MONGODB_AVAILABLE:
    # Add default admin user for testing
    sample_admin = {
        '_id': 'admin123',
        'email': 'admin@university.com',
        'password_hash': 'pbkdf2:sha256:600000$xyz...',  # Password: admin123
        'name': 'Admin User',
        'role': 'admin',
        'department': 'Administration'
    }
    if 'admin@university.com' not in str(User.find_by_email('admin@university.com')):
        db.users['admin123'] = sample_admin
        logger.info("✓ Sample admin user created")
