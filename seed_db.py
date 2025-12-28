from app import app
from models import User, Complaint
from werkzeug.security import generate_password_hash
import datetime

def seed_database():
    """Populate database with sample data"""
    with app.app_context():
        # Clear existing data (development only)
        User.collection.delete_many({})
        Complaint.collection.delete_many({})
        
        # Create admin user
        admin = {
            'email': 'admin@uop.edu.pk',
            'password': generate_password_hash('Admin@123'),
            'role': 'admin',
            'name': 'System Administrator',
            'created_at': datetime.datetime.utcnow()
        }
        User.create(admin)
        
        # Create department heads
        departments = ['Academic', 'Maintenance', 'Hostel', 'IT']
        for dept in departments:
            dept_head = {
                'email': f'{dept.lower()}@uop.edu.pk',
                'password': generate_password_hash(f'{dept}@123'),
                'role': 'department',
                'department': dept,
                'name': f'{dept} Head',
                'created_at': datetime.datetime.utcnow()
            }
            User.create(dept_head)
        
        # Create sample students
        for i in range(5):
            student = {
                'email': f'student{i}@uop.edu.pk',
                'password': generate_password_hash('Student@123'),
                'role': 'student',
                'name': f'Student {i+1}',
                'registration_no': f'UOP{2024001+i}',
                'created_at': datetime.datetime.utcnow()
            }
            User.create(student)
        
        print("✓ Database seeded successfully!")

if __name__ == '__main__':
    seed_database()