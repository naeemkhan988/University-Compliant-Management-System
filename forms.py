from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed
from wtforms import StringField, PasswordField, TextAreaField, FileField, SubmitField, SelectField, BooleanField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from models import User

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')

class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    role = SelectField('Role', choices=[
        ('user', 'User'),
        ('department', 'Department Staff'),
        ('admin', 'Administrator')
    ], validators=[DataRequired()])
    submit = SubmitField('Register')

    def validate_email(self, email):
        user = User.find_by_email(email.data)
        if user:
            raise ValidationError('Email already registered. Please login.')

class ComplaintForm(FlaskForm):
    text = TextAreaField('Describe Your Issue', validators=[
        DataRequired(),
        Length(min=10, max=500, message='Description must be 10-500 characters')
    ])
    image = FileField('Attach Image (Optional)', validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif'], 'Images only!')
    ])
    priority = SelectField('Priority', choices=[
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Urgent', 'Urgent')
    ])
    submit = SubmitField('Submit Complaint')

class FeedbackForm(FlaskForm):
    rating = SelectField('Satisfaction Rating', choices=[
        ('1', '⭐ Poor'),
        ('2', '⭐⭐ Fair'),
        ('3', '⭐⭐⭐ Good'),
        ('4', '⭐⭐⭐⭐ Very Good'),
        ('5', '⭐⭐⭐⭐⭐ Excellent')
    ], validators=[DataRequired()])
    comments = TextAreaField('Additional Comments')
    submit = SubmitField('Submit Feedback')