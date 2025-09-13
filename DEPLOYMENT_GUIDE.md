# 🚀 Fly.io Deployment Guide - FREE Academic Proctoring Platform

Your Flask proctoring platform is ready to deploy on Fly.io with their free subdomain!

## 📋 What You'll Get

- **Free subdomain:** `yourapp.fly.dev` 
- **Free hosting:** 3 shared VMs + global deployment
- **Free SSL:** Automatic HTTPS certificate
- **Free email:** 9,000 emails/month with Brevo (completely free!)
- **Real-time features:** WebSocket support for proctoring
- **Database:** PostgreSQL (add-on available)

## 🛠️ Prerequisites

1. **Fly.io Account:** Sign up at [fly.io](https://fly.io)
2. **Brevo Account:** Sign up at [brevo.com](https://brevo.com) (formerly Sendinblue) for free email service
3. **Fly CLI:** Install the command-line tool

## 📦 Step 1: Install Fly CLI

**Windows:**
```powershell
pwsh -c "iwr https://fly.io/install.ps1 -useb | iex"
```

**Mac/Linux:**
```bash
curl -L https://fly.io/install.sh | sh
```

**Verify installation:**
```bash
flyctl version
```

## 🔑 Step 2: Set Up Brevo Email Service (100% FREE)

### Create Brevo Account:
1. Go to [brevo.com](https://brevo.com) (formerly Sendinblue)
2. Sign up for free account (no credit card required!)
3. Navigate to **SMTP & API** → **SMTP**
4. Get your SMTP credentials:
   - **SMTP Server:** `smtp-relay.brevo.com`
   - **Port:** `587`
   - **Username:** Your Brevo login email
   - **Password:** Your SMTP key (generate one in settings)

### Note Down Credentials:
```
BREVO_SMTP_USERNAME=your-email@gmail.com
BREVO_SMTP_PASSWORD=your-smtp-key  
BREVO_SENDER_EMAIL=noreply@yourdomain.com
```

## 🚀 Step 3: Deploy to Fly.io

### 1. Login to Fly.io:
```bash
flyctl auth login
```

### 2. Initialize Your App:
```bash
# Navigate to your project directory
cd /path/to/your/proctoring-platform

# Launch the app (this will use our existing fly.toml)
flyctl launch --no-deploy
```

**When prompted:**
- **App name:** Choose something unique like `proctoring-platform-yourname-2025`
- **Region:** Choose closest to your users (e.g., `ord` for US)
- **PostgreSQL database:** Say **YES** (free tier available)
- **Deploy now:** Say **NO** (we need to set environment variables first)

### 3. Set Up Database (Critical Step):
```bash
# Create PostgreSQL database if not created during launch
flyctl postgres create --name yourappname-db --region ord

# Attach database to your app (this sets DATABASE_URL automatically)
flyctl postgres attach yourappname-db -a yourappname

# Verify DATABASE_URL is set
flyctl secrets list | grep DATABASE_URL
```

### 4. Set Environment Variables:
```bash
# Set your session secret (generate a random string)
flyctl secrets set SESSION_SECRET=$(openssl rand -base64 32)

# Set Brevo email credentials
flyctl secrets set BREVO_SMTP_USERNAME=your-brevo-email@gmail.com
flyctl secrets set BREVO_SMTP_PASSWORD=your-brevo-smtp-key
flyctl secrets set BREVO_SENDER_EMAIL=noreply@yourdomain.com
flyctl secrets set BREVO_SENDER_NAME="Your Platform Name"

# Set Flask environment
flyctl secrets set FLASK_ENV=production
flyctl secrets set DEBUG=False
```

### 5. Deploy Your App:
```bash
flyctl deploy
```

### 6. Check Your Deployment:
```bash
# See your app status
flyctl status

# View logs
flyctl logs

# Open your app in browser
flyctl open
```

## 🎯 Your App URLs

After deployment, you'll get:
- **Main app:** `https://yourappname.fly.dev`
- **Admin login:** `https://yourappname.fly.dev/login`
- **Dashboard:** `https://yourappname.fly.dev/dashboard`

## 📧 Email Configuration Status

Once deployed with Brevo credentials:
- **Free limit:** 9,000 emails/month (300 per day)
- **Features:** User verification, login notifications, violation alerts
- **Delivery:** Professional SMTP with excellent deliverability

## 🔧 Common Issues & Solutions

### Issue 1: App Won't Start
```bash
# Check logs for errors
flyctl logs

# Common fix: Check environment variables
flyctl secrets list

# Verify DATABASE_URL is set
flyctl secrets list | grep DATABASE_URL
```

### Issue 2: Real-time Features Not Working
```bash
# Check if eventlet worker is running
flyctl logs | grep eventlet

# Verify WebSocket connections in browser developer tools
# Look for successful Socket.IO handshake
```

### Issue 3: Database Connection Issues
```bash
# Check database status
flyctl postgres connect -a your-postgres-app

# Attach database if missing
flyctl postgres attach yourappname-db -a yourappname

# View database URL
flyctl secrets list | grep DATABASE_URL
```

### Issue 3: Email Not Sending
```bash
# Verify Brevo credentials
flyctl secrets list | grep BREVO

# Check logs for email errors
flyctl logs | grep -i email
```

## 🎓 First Time Setup

After deployment:

1. **Visit your app:** `https://yourappname.fly.dev`
2. **Register as admin:** Create the first admin account
3. **Test email:** Check if verification emails work
4. **Create courses/quizzes:** Set up your academic content
5. **Test proctoring:** Verify camera and violation detection

## 💰 Cost Breakdown

- **Fly.io hosting:** FREE (3 shared VMs)
- **Brevo email:** FREE (9,000 emails/month)  
- **SSL certificate:** FREE (automatic)
- **Domain:** FREE (yourapp.fly.dev subdomain)
- **Total monthly cost:** $0.00

## 🔄 Updating Your App

When you make changes:
```bash
# Deploy updates
flyctl deploy

# View deployment status
flyctl status
```

## 📱 App Management

### Useful Commands:
```bash
# Scale your app
flyctl scale count 2

# View app info
flyctl info

# SSH into your app
flyctl ssh console

# View secrets
flyctl secrets list

# Remove app (if needed)
flyctl apps destroy yourappname
```

## 🎉 You're All Set!

Your academic proctoring platform is now live on Fly.io with:
- ✅ Professional domain with SSL
- ✅ Real-time proctoring features  
- ✅ Email verification system
- ✅ Violation tracking and alerts
- ✅ Multi-user roles (admin/host/participant)
- ✅ Quiz creation and management

**Your platform URL:** `https://yourappname.fly.dev`

Share this URL with your students and professors - your academic project is ready for use!