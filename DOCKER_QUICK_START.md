# 🐳 Docker Quick Start - 5 Minutes

## Step 1: Install Docker

**Windows/Mac:**
- Download Docker Desktop: https://docs.docker.com/get-docker/
- Install and start Docker Desktop

**Linux:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

## Step 2: Configure API Keys

```bash
# Copy template
copy env_template.txt .env

# Edit and add your API keys
notepad .env
```

## Step 3: Build & Run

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

## Step 4: Access

Open: **http://localhost:8501**

---

## 🌐 Want Public Access?

### Get ngrok

1. Sign up: https://dashboard.ngrok.com/
2. Get authtoken: https://dashboard.ngrok.com/get-started/your-authtoken
3. Add to `.env`: `NGROK_AUTHTOKEN=your_token`

### Run with ngrok

```bash
deploy.bat run-ngrok
```

Get your public URL from: http://localhost:4040

---

## 📋 Common Commands

```bash
# View logs
deploy.bat logs

# Stop app
deploy.bat stop

# Restart app
deploy.bat restart

# Run PDF ingestion
deploy.bat ingest

# Check status
deploy.bat status
```

---

## 🆘 Problems?

1. **Docker not starting:** Restart Docker Desktop
2. **Port 8501 in use:** Stop other apps on port 8501
3. **Can't access:** Try http://127.0.0.1:8501

See **DEPLOYMENT_GUIDE.md** for detailed help!

---

**That's it! Your app is now running in Docker! 🎉**

