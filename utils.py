from flask_mail import Message
from config import Config
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import qrcode
from io import BytesIO
import base64
def send_email(to, subject, body, html=None):
    """Send email with optional HTML"""
    try:
        msg = Message(subject, sender=Config.MAIL_USERNAME, recipients=[to])
        msg.body = body
        if html:
            msg.html = html
        # mail.send(msg)  # Uncomment when email configured
        return True
    except Exception as e:
        print(f'Email error: {str(e)}')
        return False

def save_image(file):
    """Save uploaded file"""
    if file and file.filename:
        try:
            filename = secure_filename(file.filename)
            filename = f"{datetime.now().timestamp()}_{filename}"
            path = os.path.join(Config.UPLOAD_FOLDER, filename)
            os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
            file.save(path)
            return f'/static/uploads/{filename}'
        except:
            return None
    return None

def notify_user(user_email, message, notification_type='info'):
    """Send notification to user"""
    send_email(user_email, 'UCMS Notification', message)
    # Optional: Save to DB for in-app notifications

def generate_complaint_qr(complaint_id):
    """Generate QR code for complaint tracking"""
    qr = qrcode.QRCode(version=1, box_size=10)
    qr.add_data(f'https://ucms.uop.edu.pk/complaint/{complaint_id}')
    qr.make(fit=True)
    img = qr.make_image()
    buf = BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode()

def format_datetime(dt):
    """Format datetime for display"""
    return dt.strftime('%d-%m-%Y %H:%M') if dt else 'N/A'

def get_status_color(status):
    """Return Bootstrap color class for status"""
    colors = {
        'Pending': 'warning',
        'In Progress': 'info',
        'Under Review': 'primary',
        'Resolved': 'success',
        'Rejected': 'danger',
        'Closed': 'secondary'
    }
    return colors.get(status, 'secondary')