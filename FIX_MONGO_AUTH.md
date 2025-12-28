# MongoDB Atlas Authentication Error - Fix Guide

## Error You're Getting
```
bad auth : authentication failed
```

This means MongoDB Atlas rejected the username/password.

---

## Quick Checklist

### 1. ✓ Verify Username & Password
In MongoDB Atlas:
1. Go to **Clusters** page
2. Click **Connect**
3. Select **Drivers**
4. Copy the exact connection string shown
5. **Double-check username and password match exactly**

### 2. ✓ Check IP Whitelist (Most Common Issue!)
This is the most common reason for auth failures:
1. Click **Network Access** (left sidebar)
2. Check if your IP is whitelisted
3. If not, click **Add IP Address**
4. For development: Add `0.0.0.0/0` (allows all IPs)
5. Click **Confirm**

### 3. ✓ Verify Database User Exists
1. Click **Database Access** (left sidebar)
2. Make sure user `ucms-nm` exists with password `ucms1122`
3. If not found, create new user:
   - Click **Add New Database User**
   - Username: `ucms-nm`
   - Password: `ucms1122`
   - Role: `Atlas Admin`
   - Click **Add User**

### 4. ✓ Cluster Must Be Running
1. Go to **Clusters**
2. Check status is **green** (running)
3. If paused, click **Resume**

### 5. ✓ Connection String Format
Your connection string should be:
```
mongodb+srv://ucms-nm:ucms1122@ucms.ecegmet.mongodb.net/ucms_uop?retryWrites=true&w=majority
```

**NOT** these formats:
```
❌ mongodb+srv://<ucms-nm>:<ucms1122>@ucms...  (has < and > brackets)
❌ mongodb://localhost:27017              (this is local, not Atlas)
```

---

## If You Have Special Characters in Password

If password has special characters like `@`, `#`, `!`, you need to URL encode:
- `@` → `%40`
- `#` → `%23`
- `!` → `%21`
- `:` → `%3A`

Example:
- Password: `pass@word123`
- URL encoded: `pass%40word123`
- Connection string: `mongodb+srv://ucms-nm:pass%40word123@ucms.ecegmet.mongodb.net/...`

---

## Step-by-Step Video Instructions

### In MongoDB Atlas:

1. **Login**: https://account.mongodb.com/account/login
2. **Go to Clusters** > Your Cluster
3. **Click Connect** → **Drivers** → **Python**
4. **Copy the full connection string** (everything from `mongodb+srv://...` to the end)
5. **Update `.env` file** with this exact string

### Check Network Access:

1. **Left sidebar** → **Network Access**
2. Look for your IP in the list
3. If not there:
   - Click **Add IP Address**
   - For development: `0.0.0.0/0` (allows all)
   - Click **Confirm**

### Check Database User:

1. **Left sidebar** → **Database Access**
2. Find `ucms-nm` user
3. If not there:
   - Click **Add New Database User**
   - Username: `ucms-nm`
   - Password: `ucms1122`
   - Click **Add User**

---

## Test Connection

After fixing, test with:

```bash
cd "d:\Data Science\Real user project\AI University Complaint System\ucms_project"

python -c "
from pymongo import MongoClient
uri = 'mongodb+srv://ucms-nm:ucms1122@ucms.ecegmet.mongodb.net/ucms_uop?retryWrites=true&w=majority'
try:
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    print('✓ Connection successful!')
except Exception as e:
    print(f'✗ Connection failed: {e}')
"
```

---

## Common Issues & Solutions

| Error | Solution |
|-------|----------|
| `authentication failed` | Check username/password and IP whitelist |
| `connection timeout` | Add your IP to Network Access |
| `cannot connect` | Make sure cluster is running (green status) |
| `bad auth` | URL encode password if it has special chars |

---

## After Fixing Connection

Once connection works:

```bash
# Initialize database with test data
python init_db.py

# Start the app
python app.py
```

Access: **http://127.0.0.1:5000**

Login with:
- Email: `admin@university.com`
- Password: `admin123`

---

## Need More Help?

1. Take screenshot of MongoDB Atlas cluster page
2. Verify exact username in Database Access
3. Check Network Access shows your IP (or 0.0.0.0/0)
4. Copy-paste exact connection string from MongoDB Atlas

The most common fix is **adding IP to Network Access**! 🔐
