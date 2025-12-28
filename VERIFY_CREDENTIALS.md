# VERIFY YOUR MONGODB ATLAS CREDENTIALS

## Steps to Verify:

### 1. Login to MongoDB Atlas
Visit: https://account.mongodb.com/account/login

### 2. Go to Database Access
- Click **Database Access** in left sidebar
- Look for user named **`ucms-nm`**
- If you see it, verify the password is **`ucms1122`**

### 3. If User Doesn't Exist:
- Click **Add New Database User**
- Username: `ucms-nm`
- Password: `ucms1122`
- Built-in Role: **Atlas Admin**
- Click **Add User**

### 4. Go to Network Access
- Click **Network Access** in left sidebar
- Check if your current IP is listed
- If NOT, click **Add IP Address**
- Enter: `0.0.0.0/0` (allows all IPs for development)
- Click **Confirm**

### 5. Verify Cluster Status
- Click **Clusters**
- Check status is **green** (running)
- If paused, click **Resume**

---

## After Making Changes:

```bash
python diagnose_mongo.py
```

It should show:
```
✓ TCP Connection successful
✓ Authentication successful
✓ Database access successful
✓ ALL TESTS PASSED
```

Then run:
```bash
python init_db.py
python app.py
```

---

## Need the Connection String from MongoDB Atlas?

1. Go to **Clusters** > Your Cluster
2. Click **Connect**
3. Select **Drivers** 
4. Choose **Python**
5. Copy the exact connection string shown
6. Paste it in `.env` file as `MONGO_URI=...`

Make sure you replace the `<username>` and `<password>` placeholders with your actual credentials!
