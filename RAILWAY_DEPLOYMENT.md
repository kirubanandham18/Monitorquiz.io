# 🚂 Railway Deployment Guide - FREE Academic Proctoring Platform

Deploy your Flask proctoring platform on Railway **completely free** - no credit card required and all features work!

## 📋 What You'll Get

- **Free subdomain:** `yourapp.up.railway.app` 
- **Free hosting:** $5 usage credit monthly (generous for academic use)
- **Real-time support:** Full WebSocket support for proctoring
- **Email support:** Unrestricted SMTP with Brevo
- **PostgreSQL database:** Included in free tier
- **Zero cost:** $0.00/month with usage monitoring

## ✅ **Why Railway > PythonAnywhere:**

- ✅ **SMTP works** - Full email support with Brevo
- ✅ **WebSockets work** - Real-time proctoring functions perfectly
- ✅ **No credit card** - Truly free signup
- ✅ **GitHub integration** - Deploy directly from your repo
- ✅ **PostgreSQL** - Better database support
- ✅ **Professional** - Production-ready platform

## 🛠️ Prerequisites

1. **Railway Account:** Sign up at [railway.app](https://railway.app)
2. **GitHub Account:** For code deployment
3. **Brevo Account:** Sign up at [brevo.com](https://brevo.com) for free email service

## 🔑 Step 1: Set Up Brevo Email Service (100% FREE)

### Create Brevo Account:
1. Go to [brevo.com](https://brevo.com) (formerly Sendinblue)
2. Sign up for free account (no credit card required!)
3. Navigate to **SMTP & API** → **SMTP**
4. Generate SMTP credentials:
   - **SMTP Server:** `smtp-relay.brevo.com`
   - **Port:** `587`
   - **Username:** Your Brevo login email
   - **Password:** Generate an SMTP key in settings

### Note Down Credentials:
```
BREVO_SMTP_USERNAME=your-email@gmail.com
BREVO_SMTP_PASSWORD=your-smtp-key  
BREVO_SENDER_EMAIL=noreply@yourdomain.com
```

## 🚀 Step 2: Deploy to Railway

### 1. Prepare Your Repository:
```bash
# Make sure your code is on GitHub
git add .
git commit -m "Ready for Railway deployment"
git push origin main
```

### 2. Create Railway Account:
1. Go to [railway.app](https://railway.app)
2. Click **Sign up with GitHub** (no credit card!)
3. Authorize Railway to access your repositories

### 3. Deploy Your Project:
1. Click **New Project**
2. Choose **Deploy from GitHub repo**
3. Select your proctoring platform repository
4. Railway will auto-detect it's a Python app
5. It will automatically install from requirements.txt

### 4. Add PostgreSQL Database:
1. In your Railway project dashboard
2. Click **New** → **Database** → **Add PostgreSQL**
3. Railway will automatically provision a free database
4. Note: DATABASE_URL will be auto-generated

### 5. Set Environment Variables:
In Railway dashboard, go to **Variables** and add:

```bash
# Session Security (generate random)
SESSION_SECRET=your-super-secret-session-key-here-make-it-long-and-random

# Brevo Email Service
BREVO_SMTP_USERNAME=your-email@gmail.com
BREVO_SMTP_PASSWORD=your-smtp-key
BREVO_SENDER_EMAIL=noreply@yourdomain.com
BREVO_SENDER_NAME=Your Platform Name

# Application Settings
FLASK_ENV=production
DEBUG=False
PORT=5000
```

### 6. Configure Port for Railway:
Update your main.py or add this to ensure Railway can connect:
```python
import os
from app import app

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

### 7. Deploy and Test:
1. Railway automatically deploys on every Git push
2. Wait for deployment to complete (green checkmark)
3. Click on your project to get the URL
4. Visit `https://yourapp.up.railway.app`

## 🎯 Your App URLs

After deployment:
- **Main app:** `https://yourapp.up.railway.app`
- **Admin login:** `https://yourapp.up.railway.app/login`
- **Dashboard:** `https://yourapp.up.railway.app/dashboard`

## 📧 Email Configuration Status

Your platform includes:
- **Brevo SMTP:** 9,000 emails/month (300 per day) - WORKS ON RAILWAY!
- **User verification:** Email verification for new accounts
- **Login notifications:** Security alerts for administrators
- **Violation alerts:** Real-time academic integrity notifications

## 🎮 Real-Time Features Status

✅ **WebSocket Support:** Full Flask-SocketIO support for real-time proctoring  
✅ **Camera Integration:** WebRTC works perfectly  
✅ **Live Monitoring:** Real-time violation detection  
✅ **Instant Alerts:** Live instructor notifications  

## 🔧 Common Issues & Solutions

### Issue 1: App Won't Start
```bash
# Check Railway deployment logs
# Common fix: Ensure PORT environment variable is set
# Verify all dependencies in requirements.txt
```

### Issue 2: Database Connection Error
```bash
# Railway auto-generates DATABASE_URL
# Check Variables tab - should show DATABASE_URL automatically
# Restart deployment if needed
```

### Issue 3: Email Not Sending
```bash
# Verify Brevo credentials in Variables tab
# Test SMTP connection - Railway doesn't block outbound SMTP
# Check deployment logs for email errors
```

### Issue 4: Real-time Features Not Working
```bash
# Verify WebSocket connection in browser dev tools
# Check if eventlet is installed (should be in requirements.txt)
# Ensure app.run() uses correct host/port settings
```

### Issue 5: Deployment Fails
```bash
# Check Railway build logs
# Ensure requirements.txt includes all dependencies
# Verify Python version compatibility (Railway uses 3.11 by default)
```

## 💰 Cost Breakdown

- **Railway hosting:** FREE ($5 usage credit monthly)
- **Brevo email:** FREE (9,000 emails/month)  
- **SSL certificate:** FREE (automatic HTTPS)
- **Domain:** FREE (yourapp.up.railway.app subdomain)
- **PostgreSQL database:** FREE (included in usage credit)
- **Total monthly cost:** $0.00

## 📊 Usage Monitoring

Railway provides:
- **Real-time usage metrics**
- **$5 monthly credit** (very generous for academic use)
- **Usage alerts** before hitting limits
- **Detailed logs** for debugging

## 🔄 Updating Your App

Railway auto-deploys on every Git push:
```bash
# Make changes to your code
git add .
git commit -m "Update proctoring features"
git push origin main

# Railway automatically detects and deploys changes
# Check deployment status in Railway dashboard
```

## 📱 App Management

### Useful Railway Features:
- **Automatic deployments** from GitHub
- **Environment variable management**
- **Real-time logs and metrics**
- **Database management tools**
- **Custom domain support** (when ready)

## 🎓 First Time Setup

After deployment:

1. **Visit your app:** `https://yourapp.up.railway.app`
2. **Register as admin:** Create the first admin account
3. **Test email:** Verify that verification emails work with Brevo
4. **Test real-time:** Verify camera and WebSocket connections work
5. **Create courses/quizzes:** Set up your academic content
6. **Full proctoring test:** Verify all violation detection works

## 🎉 You're All Set!

Your academic proctoring platform is now live on Railway with:
- ✅ Professional domain with SSL
- ✅ **WORKING** real-time proctoring features  
- ✅ **WORKING** email verification system with Brevo
- ✅ **WORKING** violation tracking and alerts
- ✅ Multi-user roles (admin/host/participant)
- ✅ Quiz creation and management
- ✅ **ALL FEATURES FUNCTIONAL**

**Your platform URL:** `https://yourapp.up.railway.app`

**Perfect for academic use and completely free with all features working!** 📚✨

## 🚂 **Why Railway is Better for Your Project:**

| Feature | PythonAnywhere | Railway |
|---------|---------------|---------|
| **SMTP Email** | ❌ Blocked | ✅ Works |
| **WebSockets** | ❌ No Support | ✅ Full Support |
| **Real-time Proctoring** | ❌ Broken | ✅ Perfect |
| **Credit Card** | ✅ Not Required | ✅ Not Required |
| **GitHub Integration** | ❌ Manual Upload | ✅ Auto-Deploy |
| **PostgreSQL** | ❌ MySQL Only | ✅ PostgreSQL |

**Railway = All your features work perfectly!** 🎯