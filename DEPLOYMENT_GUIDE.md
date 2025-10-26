# 🚀 Medical Agent - Deployment Guide

Complete guide for deploying your Medical Agent with Docker and ngrok.

---

## 📋 Prerequisites

### Required
- **Docker Desktop** installed
  - Windows/Mac: https://docs.docker.com/get-docker/
  - Linux: https://docs.docker.com/engine/install/
- **Git** (for pushing to repository)
- **API Keys** (Google Gemini, Cohere)

### Optional
- **ngrok account** (for public access)
  - Sign up: https://dashboard.ngrok.com/signup
  - Get authtoken: https://dashboard.ngrok.com/get-started/your-authtoken

---

## 🎯 Quick Start

### 1. Configure Environment Variables

```bash
# Copy template
cp env_template.txt .env

# Edit .env and add your API keys
# Windows:
notepad .env

# Linux/Mac:
nano .env
```

Add your keys:
```env
GOOGLE_API_KEY=your_actual_google_key
COHERE_API_KEY=your_actual_cohere_key
NGROK_AUTHTOKEN=your_ngrok_token  # Optional
```

### 2. Build and Run

**Windows:**
```bash
deploy.bat build
deploy.bat run
```

**Linux/Mac:**
```bash
chmod +x deploy.sh
./deploy.sh build
./deploy.sh run
```

### 3. Access Your App

Open browser: **http://localhost:8501**

---

## 🌐 Deploy with ngrok (Public Access)

### Setup ngrok

1. **Get ngrok authtoken:**
   - Sign up: https://dashboard.ngrok.com/
   - Copy your authtoken from: https://dashboard.ngrok.com/get-started/your-authtoken

2. **Add to .env:**
   ```env
   NGROK_AUTHTOKEN=your_authtoken_here
   ```

3. **Run with ngrok:**

**Windows:**
```bash
deploy.bat run-ngrok
```

**Linux/Mac:**
```bash
./deploy.sh run-ngrok
```

4. **Get your public URL:**
   - Open: http://localhost:4040
   - Or check terminal output
   - Share the https URL with anyone!

---

## 📦 Docker Commands

### Windows (deploy.bat)

```bash
# Build image
deploy.bat build

# Start app (local only)
deploy.bat run

# Start app with ngrok (public)
deploy.bat run-ngrok

# Stop app
deploy.bat stop

# Restart app
deploy.bat restart

# View logs
deploy.bat logs

# Run PDF ingestion
deploy.bat ingest

# Clean up
deploy.bat clean

# Check status
deploy.bat status

# Open shell in container
deploy.bat shell
```

### Linux/Mac (deploy.sh)

Same commands but use `./deploy.sh` instead of `deploy.bat`

---

## 🔧 Manual Docker Commands

If you prefer manual control:

```bash
# Build
docker-compose build

# Run locally
docker-compose up -d

# Run with ngrok
docker-compose --profile with-ngrok up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Check status
docker-compose ps

# Restart
docker-compose restart

# Open shell
docker-compose exec medical-agent /bin/bash

# Run ingest
docker-compose exec medical-agent python ingest.py
```

---

## 📤 Push to GitHub

### First Time Setup

1. **Initialize Git (if not already):**
```bash
git init
git branch -M main
```

2. **Create .gitignore** (already created)

3. **Create repository on GitHub:**
   - Go to: https://github.com/new
   - Name: `Medical-agent`
   - Don't initialize with README (we have one)

4. **Add remote and push:**
```bash
git add .
git commit -m "Initial commit: Medical Agent with Docker support"
git remote add origin https://github.com/YOUR_USERNAME/Medical-agent.git
git push -u origin main
```

### Subsequent Pushes

```bash
git add .
git commit -m "Your commit message"
git push
```

---

## ☁️ Deploy to Cloud

### Option 1: Deploy to Railway

1. **Install Railway CLI:**
```bash
npm install -g railway
```

2. **Login:**
```bash
railway login
```

3. **Initialize:**
```bash
railway init
```

4. **Add environment variables:**
```bash
railway variables set GOOGLE_API_KEY=your_key
railway variables set COHERE_API_KEY=your_key
```

5. **Deploy:**
```bash
railway up
```

6. **Get URL:**
```bash
railway open
```

### Option 2: Deploy to Render

1. Go to https://render.com
2. Click "New" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Environment**: Docker
   - **Port**: 8501
5. Add environment variables in Render dashboard
6. Deploy!

### Option 3: Deploy to Heroku

1. **Install Heroku CLI**

2. **Login:**
```bash
heroku login
```

3. **Create app:**
```bash
heroku create medical-agent-app
```

4. **Set environment variables:**
```bash
heroku config:set GOOGLE_API_KEY=your_key
heroku config:set COHERE_API_KEY=your_key
```

5. **Deploy:**
```bash
heroku container:push web
heroku container:release web
```

6. **Open:**
```bash
heroku open
```

### Option 4: Deploy to Google Cloud Run

1. **Install gcloud CLI**

2. **Login:**
```bash
gcloud auth login
```

3. **Build and push:**
```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT/medical-agent
```

4. **Deploy:**
```bash
gcloud run deploy medical-agent \
  --image gcr.io/YOUR_PROJECT/medical-agent \
  --platform managed \
  --port 8501 \
  --set-env-vars GOOGLE_API_KEY=your_key,COHERE_API_KEY=your_key
```

---

## 🔍 Troubleshooting

### Container won't start

```bash
# Check logs
docker-compose logs medical-agent

# Check if port is in use
# Windows:
netstat -ano | findstr :8501
# Linux/Mac:
lsof -i :8501
```

### Can't access app

1. Make sure container is running:
```bash
docker-compose ps
```

2. Check firewall settings

3. Try accessing: http://127.0.0.1:8501

### ngrok not working

1. Check authtoken in .env
2. Verify ngrok service is running:
```bash
docker-compose ps ngrok
```
3. Check ngrok logs:
```bash
docker-compose logs ngrok
```

### Out of memory

1. Increase Docker memory limit:
   - Docker Desktop → Settings → Resources → Memory

2. Or use lighter model in app.py

---

## 📊 Environment Variables Reference

| Variable | Required | Description |
|----------|----------|-------------|
| `GOOGLE_API_KEY` | ✅ Yes | Google Gemini API key |
| `COHERE_API_KEY` | ✅ Yes | Cohere API key for re-ranking |
| `NGROK_AUTHTOKEN` | ⚠️ Optional | For public access via ngrok |
| `LANGCHAIN_TRACING_V2` | ❌ No | Enable LangSmith tracing |
| `LANGCHAIN_API_KEY` | ❌ No | LangSmith API key |
| `LANGCHAIN_PROJECT` | ❌ No | LangSmith project name |

---

## 📁 Project Structure

```
Medical-agent/
├── app.py                      # Main application
├── ingest.py                   # PDF ingestion
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker image definition
├── docker-compose.yml          # Docker services config
├── .dockerignore              # Files to exclude from image
├── .gitignore                 # Files to exclude from git
├── .env                       # Environment variables (DO NOT COMMIT)
├── env_template.txt           # Environment template
├── deploy.sh                  # Linux/Mac deployment script
├── deploy.bat                 # Windows deployment script
├── DEPLOYMENT_GUIDE.md        # This file
├── data/
│   └── raw/                   # Your PDF files
└── faiss_index/               # Vector database (created by ingest)
```

---

## 🎯 Best Practices

1. **Never commit .env** - It's in .gitignore
2. **Use environment variables** for all secrets
3. **Monitor logs** regularly
4. **Backup your data** (data/ and faiss_index/)
5. **Update dependencies** periodically
6. **Use ngrok** for testing, proper hosting for production
7. **Set resource limits** in production

---

## 📝 Common Workflows

### Local Development
```bash
# Local without Docker
python -m streamlit run app.py

# Local with Docker
deploy.bat run
```

### Testing with Friends
```bash
# Start with ngrok
deploy.bat run-ngrok

# Share the public URL
# Check http://localhost:4040 for URL
```

### Production Deployment
```bash
# Build optimized image
docker-compose build

# Push to cloud provider
# (Railway, Render, Heroku, etc.)

# Set environment variables in cloud dashboard
```

---

## 🆘 Support

- **Docker Issues**: https://docs.docker.com/
- **ngrok Issues**: https://ngrok.com/docs
- **Streamlit Issues**: https://docs.streamlit.io/
- **General**: Check TROUBLESHOOTING.md

---

## ✅ Deployment Checklist

- [ ] Docker installed and running
- [ ] .env file created with API keys
- [ ] PDFs added to data/raw/
- [ ] Ran `deploy.bat build` (or `./deploy.sh build`)
- [ ] Ran `deploy.bat ingest` (or `./deploy.sh ingest`)
- [ ] Tested locally: http://localhost:8501
- [ ] (Optional) ngrok configured
- [ ] (Optional) Pushed to GitHub
- [ ] (Optional) Deployed to cloud

---

**🎉 Your Medical Agent is now containerized and ready to deploy!**

