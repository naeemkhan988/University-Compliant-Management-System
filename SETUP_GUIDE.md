## 🎓 AI University Complaint Management System - Setup & Installation Guide

### Prerequisites
- Python 3.8+ (tested with Python 3.10)
- MongoDB Server running locally or remote connection
- Redis Server running locally or remote connection
- pip package manager

---

### ✅ Installation Steps

#### 1. **Install Dependencies**
```bash
cd "d:\Data Science\Real user project\AI University Complaint System\ucms_project"
pip install -r requirements.txt
```

#### 2. **Train the AI Classifier Model** (First Run Only)
The project includes a training script to create the AI model:
```bash
python train_model.py
```

**Output Example:**
```
==================================================
🚀 AI Classifier Model Training
==================================================
📚 Loading training data...
✓ Loaded 25 training samples
🔧 Training TF-IDF vectorizer...
🤖 Training Logistic Regression model...
💾 Saving model to classifier.joblib...
✅ Model trained and saved successfully!
📊 Model accuracy on training data: 84.00%
```

---

### ⚙️ Configuration

#### Create `.env` File
Create a `.env` file in the project root with:

```env
# Secret Key for Flask sessions (change this!)
SECRET_KEY=your-secret-key-here

# MongoDB Connection
MONGO_URI=mongodb://localhost:27017/ucms_uop

# Email Configuration (for complaint notifications)
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Redis Connection (for Celery)
# Default: redis://localhost:6379/0
```

#### MongoDB Setup
- Make sure MongoDB is running on `localhost:27017` or update `MONGO_URI` in `.env`
- Database will be auto-created as `ucms_uop`

#### Redis Setup  
- Make sure Redis is running on `localhost:6379`
- Used for Celery task queue and caching

---

### 🚀 Running the Application

#### **Option 1: Development Mode (Simple)**
```bash
python app.py
```
The Flask app will start on `http://localhost:5000`

#### **Option 2: With Celery Worker (For Async Tasks)**

**Terminal 1 - Flask Server:**
```bash
python app.py
```

**Terminal 2 - Celery Worker:**
```bash
python run_celery.py
```

#### **Option 3: Using Flask's Built-in Server**
```bash
flask run
```

---

### 🧪 Testing the Application

#### **Quick Import Test**
```bash
python -c "from app import app; print('✅ App imported successfully!')"
```

#### **Test AI Module**
```bash
python -c "from ai_module import process_complaint; 
result = process_complaint('The WiFi in hostel is not working'); 
print('Processed:', result)"
```

#### **Run Unit Tests**
```bash
pytest tests/
```

---

### 📋 What Was Fixed

1. **Fixed EOFError in classifier.joblib**
   - Implemented lazy loading for model import
   - Model is now loaded on first use, not at import time
   - Added error handling for corrupted files

2. **Fixed python-dotenv Format**
   - Changed from `python-dotenv-1.2.1` to `python-dotenv==1.0.0` (proper pip format)

3. **Added Missing Dependencies**
   - Added `pandas` for CSV handling
   - Added `qrcode` for QR code generation  
   - Added `Pillow` for image processing

4. **Fixed Spacy Model Loading**
   - Made spacy model optional with fallback keyword extraction
   - Prevents import failures if model not installed

5. **Trained AI Model**
   - Created training dataset with 25 complaint samples
   - Trained Logistic Regression classifier (84% accuracy)
   - Saved as `classifier.joblib`

---

### 📊 Project Structure

```
ucms_project/
├── app.py                  # Main Flask application
├── ai_module.py           # AI complaint classifier & processing
├── config.py              # Configuration management
├── models.py              # Database models
├── forms.py               # WTForms for validation
├── utils.py               # Utility functions
├── decorators.py          # Custom decorators
├── constants.py           # Application constants
├── train_model.py         # Model training script
├── run_celery.py          # Celery worker script
├── seed_db.py             # Database seeding script
├── requirements.txt       # Python dependencies
├── classifier.joblib      # Trained AI model
├── training_data.csv      # Training dataset
├── .env                   # Environment variables (create this)
├── static/                # Static assets (CSS, JS, images)
├── templates/             # HTML templates
├── tests/                 # Unit tests
├── migrations/            # Database migrations
└── logs/                  # Application logs
```

---

### 🔧 Troubleshooting

#### **Problem: "No module named 'joblib'"**
- Solution: Run `pip install -r requirements.txt`

#### **Problem: "EOFError: Ran out of input"**
- Solution: The classifier.joblib is corrupted
- Fix: Run `python train_model.py` to retrain

#### **Problem: "Can't connect to MongoDB"**
- Solution: Ensure MongoDB is running
- Windows: `mongod` in PowerShell
- Or update MONGO_URI in `.env`

#### **Problem: "Can't connect to Redis"**
- Solution: Ensure Redis is running
- Windows: Start Redis service or run redis-server
- Or update CELERY_BROKER_URL in `config.py`

#### **Problem: Spacy model not found**
- Solution: This is handled gracefully - app will use fallback keyword extraction
- Optional: `python -m spacy download en_core_web_sm`

---

### 📝 Default Test Credentials

Check `seed_db.py` for default user setup, or register a new account via the registration form.

---

### 🎯 Features

✅ User registration and authentication  
✅ Complaint submission with image uploads  
✅ AI-powered complaint classification  
✅ Automatic routing to departments  
✅ Real-time notifications via WebSockets  
✅ Department-wise analytics dashboards  
✅ Admin user management panel  
✅ Asynchronous email notifications  
✅ Complaint tracking and status updates  

---

### 📞 Support

For issues or questions, review the error messages in:
- Terminal output
- Application logs in `logs/` directory
- MongoDB error logs
- Celery worker output

---

**Last Updated:** December 23, 2025  
**Status:** ✅ Ready for Development/Testing
