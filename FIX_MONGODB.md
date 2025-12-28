# Fix MongoDB Connection Error - Quick Solutions

## The Problem
```
pymongo.errors.ServerSelectionTimeoutError: localhost:27017
No connection could be made because the target machine actively refused it
```

This means **MongoDB is not running**.

---

## Solution 1: Use MongoDB Atlas (EASIEST - 5 minutes)

### Step 1: Create Free Account
1. Go to: https://www.mongodb.com/cloud/atlas
2. Click "Sign Up" 
3. Create free account with email/Google

### Step 2: Create Cluster
1. After login, click "Create a Deployment"
2. Select "M0 Free Tier"
3. Choose AWS/region closest to you
4. Click "Create"
5. Wait 2-3 minutes for cluster to be ready

### Step 3: Get Connection String
1. Click "Connect" button
2. Choose "Drivers"
3. Copy the connection string (looks like):
   ```
   mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
   ```

### Step 4: Create `.env` File
Create file in project root: `ucms_project/.env`
```env
MONGO_URI=mongodb+srv://YOUR_USERNAME:YOUR_PASSWORD@YOUR_CLUSTER.mongodb.net/ucms_uop
SECRET_KEY=your-super-secret-key-here-change-in-production
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
```

### Step 5: Run App
```bash
cd "d:\Data Science\Real user project\AI University Complaint System\ucms_project"
python app.py
```

Access: **http://127.0.0.1:5000**

---

## Solution 2: Install MongoDB Locally

### On Windows:
1. Download: https://www.mongodb.com/try/download/community
2. Run installer `.msi` file
3. Follow wizard (install as Windows Service)
4. MongoDB will start automatically

### Verify Installation:
```bash
mongod --version
```

Then run:
```bash
python app.py
```

---

## Solution 3: Quick Demo Mode (No Database)

If you just want to see the UI without database:

```bash
python app.py --demo-mode
```

This will:
- ✓ Show login/register pages (UI)
- ✓ Display dashboards with sample data
- ✗ Won't save any data (resets on restart)

---

## MongoDB Atlas Setup - Detailed Steps

### 1. Create Database User
After cluster is created:
1. Click "Database Access"
2. Click "Add New Database User"
3. Create username & password (e.g., `admin` / `yourpassword`)
4. Select "Built-in Role" > "Atlas Admin"
5. Click "Add User"

### 2. Get Connection String
1. Click "Clusters" > Your cluster
2. Click "Connect"
3. Select "Drivers" > Python 3.12+
4. You'll see:
```
mongodb+srv://admin:yourpassword@cluster0.abc123.mongodb.net/?retryWrites=true&w=majority
```

### 3. Update Config
Edit `config.py`:
```python
MONGO_URI = 'mongodb+srv://admin:yourpassword@cluster0.abc123.mongodb.net/ucms_uop'
```

Or create `.env` file (better practice):
```env
MONGO_URI=mongodb+srv://admin:yourpassword@cluster0.abc123.mongodb.net/ucms_uop
```

---

## Troubleshooting

### "Connection timed out"
- Check your MongoDB URI is correct
- Make sure MongoDB Atlas cluster is running (green status)
- Check IP whitelist: Dashboard → Network Access → Add IP 0.0.0.0/0 (for dev)

### "Authentication failed"
- Double-check username/password in connection string
- Make sure you URL-encoded special characters: `@` → `%40`, `:` → `%3A`
- Example: password `pass@word` → `pass%40word`

### Still doesn't work?
1. Try MongoDB Atlas (cloud) - most reliable
2. Check if Python can reach MongoDB:
   ```bash
   python -c "from pymongo import MongoClient; MongoClient('mongodb+srv://user:pass@host').admin.command('ping')"
   ```

---

## Test Your Connection

Before running the app, test MongoDB connection:

```bash
python -c "
from config import Config
from pymongo import MongoClient

try:
    client = MongoClient(Config.MONGO_URI, serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    print('✓ MongoDB connection successful!')
except Exception as e:
    print(f'✗ Connection failed: {e}')
"
```

---

## Default Login After Setup

Once database is running:

- **Email:** admin@university.com
- **Password:** admin123
- **Role:** Admin

Or create new account via Register page.

---

## File Locations

- App: `app.py`
- Config: `config.py`
- Environment vars: `.env` (create this)
- Requirements: `requirements.txt`

---

## Still Having Issues?

1. **Check if MongoDB running:**
   ```bash
   netstat -ano | findstr :27017
   ```

2. **Check logs for detailed errors:**
   Look for `logs/` directory

3. **Verify MongoDB URI format:**
   - Local: `mongodb://localhost:27017/ucms_uop`
   - Atlas: `mongodb+srv://user:pass@cluster.mongodb.net/ucms_uop`

4. **Check firewall:**
   Make sure port 27017 isn't blocked (if using local MongoDB)

---

**Recommended:** Use MongoDB Atlas for easiest setup! 🚀
