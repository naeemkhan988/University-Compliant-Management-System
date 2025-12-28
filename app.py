from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, current_user, logout_user, login_required, UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from models import User, Complaint
from forms import LoginForm, RegisterForm, ComplaintForm, FeedbackForm
from ai_module import process_complaint
from utils import send_email, save_image, notify_user
from flask_mail import Mail
from flask_socketio import SocketIO, emit
import bson.objectid

app = Flask(__name__)
app.config.from_object(Config)
mail = Mail(app)
socketio = SocketIO(app, cors_allowed_origins="*", logger=True, engineio_logger=True)
print("SocketIO Initialized with Logging")


login_manager = LoginManager(app)
login_manager.login_view = 'login'

class FlaskUser(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data.get('_id') or user_data.get('id'))
        self.email = user_data.get('email')
        self.role = user_data.get('role', 'student')
        self.name = user_data.get('name') or user_data.get('email', '').split('@')[0]

@login_manager.user_loader
def load_user(user_id):
    user_data = User.find_by_id(user_id)
    return FlaskUser(user_data) if user_data else None

def process_complaint_sync(complaint_id, text, image_path, user_id, user_email):
    """Process complaint synchronously (without Celery)"""
    try:
        corrected, normalized, keywords, department = process_complaint(text)
        Complaint.collection.update_one({'_id': complaint_id}, {
            '$set': {
                'corrected_text': corrected,
                'normalized_text': normalized,
                'keywords': keywords,
                'department': department,
                'image': image_path
            }
        })
        # Notify user (real-time)
        socketio.emit('notification', {
            'msg': f'Complaint processed! Routed to {department}',
            'type': 'success'
        }, room=user_id)
        print(f'Complaint {complaint_id} routed to {department}')
    except Exception as e:
        print(f'Error processing complaint: {e}')

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user_data = User.find_by_email(form.email.data)
        if user_data and check_password_hash(user_data.get('password_hash') or user_data.get('password'), form.password.data):
            user = FlaskUser(user_data)
            login_user(user, remember=form.remember_me.data)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        flash('Invalid email or password', 'danger')
    elif request.method == 'POST':
        # Debug: show form errors
        print(f"Form validation failed. Errors: {form.errors}")
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"{field}: {error}", 'danger')
    return render_template('auth/login.html', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        hashed_pw = generate_password_hash(form.password.data)
        user_data = {
            'email': form.email.data, 
            'password_hash': hashed_pw, 
            'name': form.email.data.split('@')[0],
            'role': form.role.data if hasattr(form, 'role') else 'student'
        }
        User.create(user_data)
        flash('Registered successfully')
        return redirect(url_for('login'))
    return render_template('auth/register.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/submit_complaint', methods=['GET', 'POST'])
@login_required
def submit_complaint():
    form = ComplaintForm()
    if form.validate_on_submit():
        image_path = save_image(form.image.data) if form.image.data else None
        complaint_data = {
            'user_id': current_user.id,
            'description': form.text.data,
            'original_text': form.text.data,
            'priority': form.priority.data,
            'status': 'Pending'
        }
        result = Complaint.create(complaint_data)
        complaint_id = result.inserted_id
        # Process complaint synchronously
        process_complaint_sync(complaint_id, form.text.data, image_path, current_user.id, current_user.email)
        flash('Complaint submitted successfully!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('user/submit_complaint.html', form=form)

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        analytics = list(Complaint.analytics()) if hasattr(Complaint, 'analytics') else []
        return render_template('admin/admin_dashboard.html', analytics=analytics)
    elif current_user.role in ['department']:
        complaints = Complaint.find_by_department(current_user.role)
        return render_template('department/dept_dashboard.html', complaints=complaints)
    else:
        # Get user's complaints
        complaints = list(Complaint.find_by_user(current_user.id)) if hasattr(Complaint, 'find_by_user') else []
        
        # Calculate counts for stats cards
        pending_count = sum(1 for c in complaints if c.get('status') == 'Pending')
        in_progress_count = sum(1 for c in complaints if c.get('status') == 'In Progress')
        resolved_count = sum(1 for c in complaints if c.get('status') == 'Resolved')
        total_count = len(complaints)
        
        # Get statistics for charts
        dept_stats = list(Complaint.analytics()) if hasattr(Complaint, 'analytics') else []
        status_stats = [
            {'status': 'Pending', 'count': pending_count},
            {'status': 'In Progress', 'count': in_progress_count},
            {'status': 'Resolved', 'count': resolved_count}
        ]
        
        return render_template('user/dashboard.html', 
                               complaints=complaints, 
                               dept_stats=dept_stats, 
                               status_stats=status_stats,
                               pending_count=pending_count,
                               in_progress_count=in_progress_count,
                               resolved_count=resolved_count,
                               total_count=total_count)

@app.route('/update_status/<complaint_id>/<status>')
@login_required
def update_status(complaint_id, status):
    if current_user.role not in ['admin', 'department']:
        flash('Unauthorized')
        return redirect(url_for('dashboard'))
    Complaint.update_status(bson.objectid.ObjectId(complaint_id), status)
    complaint = Complaint.collection.find_one({'_id': bson.objectid.ObjectId(complaint_id)})
    
    # Notify user (real-time notification)
    socketio.emit('notification', {
        'msg': f'Your complaint status updated to {status}',
        'type': 'info'
    }, room=str(complaint['user_id']))

    # Notify dashboard (real-time status update)
    socketio.emit('status_update', {
        'complaint_id': str(complaint_id),
        'status': status
    }, room=str(complaint['user_id']))
    
    # Notify user (Email)
    user_data = User.find_by_id(str(complaint['user_id']))
    if user_data:
        notify_user(user_data['email'], f'Your complaint status updated to {status}')
    return redirect(url_for('dashboard'))

@app.route('/feedback/<complaint_id>', methods=['GET', 'POST'])
@login_required
def feedback(complaint_id):
    form = FeedbackForm()
    if form.validate_on_submit():
        # Save feedback to DB (add field to Complaint)
        Complaint.collection.update_one({'_id': bson.objectid.ObjectId(complaint_id)}, {'$set': {'feedback': form.comments.data, 'rating': form.rating.data}})
        flash('Feedback submitted')
        return redirect(url_for('dashboard'))
    return render_template('shared/feedback.html', form=form)

@app.route('/complaint/<complaint_id>')
@login_required
def complaint_detail(complaint_id):
    try:
        complaint = Complaint.collection.find_one({'_id': bson.objectid.ObjectId(complaint_id)})
        if not complaint:
            flash('Complaint not found', 'danger')
            return redirect(url_for('dashboard'))
        return render_template('user/complaint_detail.html', complaint=complaint)
    except Exception as e:
        flash(f'Error: {str(e)}', 'danger')
        return redirect(url_for('dashboard'))

# ============== Additional Routes ==============

@app.route('/notifications')
@login_required
def notifications():
    # Simple notifications page
    return render_template('user/notifications.html', notifications=[])

@app.route('/dept_dashboard')
@login_required
def dept_dashboard():
    if current_user.role not in ['department', 'admin']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    complaints = Complaint.find_by_department(current_user.role)
    return render_template('department/dept_dashboard.html', complaints=complaints)

@app.route('/manage_complaints')
@login_required
def manage_complaints():
    if current_user.role not in ['department', 'admin']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    complaints = list(Complaint.collection.find()) if hasattr(Complaint, 'collection') else []
    return render_template('admin/manage_complaints.html', complaints=complaints)

@app.route('/dept_analytics')
@login_required
def dept_analytics():
    if current_user.role not in ['department', 'admin']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    analytics = list(Complaint.analytics()) if hasattr(Complaint, 'analytics') else []
    return render_template('department/analytics.html', analytics=analytics)

@app.route('/admin_dashboard')
@login_required
def admin_dashboard():
    if current_user.role != 'admin':
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    analytics = list(Complaint.analytics()) if hasattr(Complaint, 'analytics') else []
    users = list(User.collection.find()) if hasattr(User, 'collection') else []
    return render_template('admin/admin_dashboard.html', analytics=analytics, users=users)

@app.route('/manage_users')
@login_required
def manage_users():
    if current_user.role != 'admin':
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    users = list(User.collection.find()) if hasattr(User, 'collection') else []
    return render_template('admin/manage_users.html', users=users)

@app.route('/reports')
@login_required
def reports():
    if current_user.role != 'admin':
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    return render_template('admin/reports.html')

@app.route('/system_settings')
@login_required
def system_settings():
    if current_user.role != 'admin':
        flash('Unauthorized access', 'danger')
        return redirect(url_for('dashboard'))
    return render_template('admin/settings.html')

@socketio.on('connect')
def handle_connect():
    if current_user.is_authenticated:
        from flask import request
        # Join a room named after the user's ID
        from flask_socketio import join_room
        join_room(str(current_user.id))
        print(f"User {current_user.id} connected and joined room.")

if __name__ == '__main__':
    # Use socketio.run instead of app.run
    socketio.run(app, debug=True, port=5000, use_reloader=False, allow_unsafe_werkzeug=True)