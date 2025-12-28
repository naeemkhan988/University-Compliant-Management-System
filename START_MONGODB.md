# Starting MongoDB

## Option 1: MongoDB Community Edition (Windows)

1. **Download MongoDB Community** from https://www.mongodb.com/try/download/community
2. **Run the installer** and follow the setup wizard
3. **MongoDB will be installed as a Windows Service** and start automatically
4. **Verify MongoDB is running:**
   ```
   mongod --version
   ```

## Option 2: Using MongoDB Atlas (Cloud - Easiest)

1. Go to https://www.mongodb.com/cloud/atlas
2. Create a free account
3. Create a cluster
4. Get your connection string (looks like: `mongodb+srv://username:password@cluster.mongodb.net/database`)
5. Update your `.env` file:
   ```
   MONGO_URI=mongodb+srv://your-username:your-password@cluster.mongodb.net/ucms_uop
   ```

## Option 3: Docker (if you have Docker installed)

```bash
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

## Check if MongoDB is Running

```bash
# In PowerShell or Command Prompt
netstat -ano | findstr :27017
```

If you see a listening port on 27017, MongoDB is running!
