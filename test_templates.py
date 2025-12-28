#!/usr/bin/env python
"""
Test app without MongoDB to check templates work
"""

import sys
from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, SelectField
from wtforms.validators import DataRequired, Email

# Create a minimal Flask app for testing
app = Flask(__name__, template_folder='templates')
app.config['SECRET_KEY'] = 'test-secret-key'
app.config['WTF_CSRF_ENABLED'] = False

class TestLoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')

class TestComplaintForm(FlaskForm):
    text = StringField('Description', validators=[DataRequired()])
    image = SubmitField('Image')
    category = SelectField('Category', choices=[('Academic', 'Academic')])
    submit = SubmitField('Submit')

class TestRegisterForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired()])
    role = SelectField('Role', choices=[('user', 'User')])
    submit = SubmitField('Register')

@app.route('/')
def index():
    return 'Home'

@app.route('/login', methods=['GET', 'POST'])
def login():
    form = TestLoginForm()
    return render_template('auth/login.html', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = TestRegisterForm()
    return render_template('auth/register.html', form=form)

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    form = TestComplaintForm()
    return render_template('user/submit_complaint.html', form=form)

@app.route('/dashboard')
def dashboard():
    return render_template('user/dashboard.html', complaints=[])

if __name__ == '__main__':
    print("\n" + "="*60)
    print("[TEST] Testing Template Rendering")
    print("="*60)
    
    with app.test_client() as client:
        print("\n[*] Testing /login route...")
        resp = client.get('/login')
        if resp.status_code == 200 and 'login' in resp.data.decode().lower():
            print("  [PASS] Login template renders correctly")
        else:
            print(f"  [FAIL] Login template failed: {resp.status_code}")
            sys.exit(1)
        
        print("\n[*] Testing /register route...")
        resp = client.get('/register')
        if resp.status_code == 200 and 'register' in resp.data.decode().lower():
            print("  [PASS] Register template renders correctly")
        else:
            print(f"  [FAIL] Register template failed: {resp.status_code}")
            sys.exit(1)
        
        print("\n[*] Testing /submit route...")
        resp = client.get('/submit')
        if resp.status_code == 200:
            print("  [PASS] Submit complaint template renders correctly")
        else:
            print(f"  [FAIL] Submit template failed: {resp.status_code}")
            sys.exit(1)
    
    print("\n" + "="*60)
    print("[SUCCESS] All templates rendering successfully!")
    print("="*60)
    print("\nYou can now run the app with: python app.py")
    print("Or use the startup script: python run.py")
