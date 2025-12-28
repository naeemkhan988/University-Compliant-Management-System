# MongoDB Atlas Setup Instructions

## ⚠️ CRITICAL: Authentication Failed

The application is getting **"bad auth : authentication failed"** when trying to connect to MongoDB Atlas with credentials:
- **Username:** `ucms-nm`
- **Password:** `ucms1122`
- **Cluster:** `ucms.ecegmet.mongodb.net`

## Steps to Fix (Do in MongoDB Atlas Console)

### 1. Create/Verify Database User
1. Go to [MongoDB Atlas](https://cloud.mongodb.com/)
2. Login to your account
3. Select your project: **"AI University Complaint System"** (or find it in the list)
4. Click **"Database Access"** in the left sidebar (under Security)
5. Look for user **"ucms-nm"**
   - **If user doesn't exist:**
     - Click **"Add New Database User"**
     - Set **Username:** `ucms-nm`
     - Set **Password:** `ucms1122`
     - Confirm password: `ucms1122`
     - **Role:** Select "Atlas Admin" (gives full permissions for development)
     - Click **"Add User"**
   
   - **If user exists:**
     - Click the **"..."** menu next to it
     - Select **"Edit Password"**
     - Set new password: `ucms1122`
     - Click **"Update Password"**

### 2. Configure Network Access
1. Still in the left sidebar, click **"Network Access"** (under Security)
2. Look at **IP Whitelist** section
3. Click **"Add IP Address"** button
4. In the popup:
   - Choose **"Allow Access from Anywhere"** (for development)
   - Or enter your IP: Click **"Add Current IP Address"**
5. Click **"Confirm"**
6. Wait 5-10 minutes for the changes to propagate

### 3. Verify Cluster is Running
1. Go to **"Clusters"** (left sidebar, under Data Services)
2. Find your cluster **"ucms"**
3. Check if it shows a **green "Running"** status
   - If it shows **"Paused":** Click **"Resume"** to start it
   - This might take 1-2 minutes to fully start

### 4. Get Connection String (Verify it's Correct)
1. Click on your cluster **"ucms"**
2. Click **"Connect"** button
3. Choose **"Connect with MongoDB Compass"** or **"Connect Your Application"**
4. Copy the connection string
5. It should look like:
   ```
   mongodb+srv://ucms-nm:ucms1122@ucms.ecegmet.mongodb.net/ucms_uop?retryWrites=true&w=majority
   ```
6. Compare with what's in `.env` file

---

## What Each Step Does

| Step | Purpose |
|------|---------|
| Create Database User | Gives PyMongo permission to authenticate |
| Configure Network Access | Allows your computer's IP to connect |
| Verify Cluster Running | MongoDB server must be active |
| Connection String | Must match credentials exactly |

---

## After You Complete These Steps

Once MongoDB Atlas is configured:

1. **Stop Flask app** (Ctrl+C in terminal where it's running)

2. **Initialize MongoDB with test data:**
   ```bash
   python init_mongodb.py
   ```

3. **Start Flask app again:**
   ```bash
   python app.py
   ```

4. **Visit the app:**
   ```
   http://127.0.0.1:5000
   ```

5. **Login with test account:**
   - Email: `admin@university.com`
   - Password: `admin123`

---

## Troubleshooting

### Still getting "bad auth: authentication failed"?
- ❌ User `ucms-nm` doesn't exist in Database Access → Create it
- ❌ Password is different → Update it to `ucms1122`
- ❌ IP not whitelisted → Add it in Network Access
- ❌ Cluster is paused → Resume it
- ❌ Changes not propagated yet → Wait 5-10 minutes and try again

### Can't find MongoDB Atlas console?
- Go to https://cloud.mongodb.com/
- If not logged in, login with your credentials
- Select your project from the list
- You should see your clusters on the dashboard

### Still need help?
Run the MongoDB test script:
```bash
python -c "from pymongo import MongoClient; client = MongoClient('mongodb+srv://ucms-nm:ucms1122@ucms.ecegmet.mongodb.net/'); client.admin.command('ping'); print('✓ Connection successful!')"
```

If this fails, MongoDB Atlas isn't configured yet.

