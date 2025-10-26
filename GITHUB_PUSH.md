# 📤 How to Push to GitHub

## First Time Setup

### 1. Create GitHub Repository

1. Go to: https://github.com/new
2. Repository name: `Medical-agent`
3. Description: `AI-powered medical assistant with RAG, image analysis, and multi-agent workflow`
4. **DON'T** check "Initialize with README" (we have one)
5. Click "Create repository"

### 2. Initialize Git (if needed)

```bash
# Check if git is initialized
git status

# If not initialized, run:
git init
git branch -M main
```

### 3. Configure Git (if needed)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 4. Add All Files

```bash
# Add all files
git add .

# Check what will be committed
git status

# Make sure .env is NOT listed (it should be ignored)
```

### 5. Commit

```bash
git commit -m "Initial commit: Medical Agent with Docker, ngrok, and deployment support"
```

### 6. Add Remote

```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/Medical-agent.git

# Verify
git remote -v
```

### 7. Push

```bash
git push -u origin main
```

If you get an error about authentication:
- Use a Personal Access Token instead of password
- Get token from: https://github.com/settings/tokens

---

## Subsequent Updates

```bash
# 1. Check status
git status

# 2. Add changes
git add .

# 3. Commit
git commit -m "Description of changes"

# 4. Push
git push
```

---

## 📋 Pre-Push Checklist

- [ ] ✅ `.env` is in `.gitignore` (NEVER commit API keys!)
- [ ] ✅ Sensitive data excluded
- [ ] ✅ README.md is complete
- [ ] ✅ All scripts are executable
- [ ] ✅ Documentation is up to date

---

## 🔐 What Gets Ignored?

Check `.gitignore` file. These are NOT pushed:
- ✅ `.env` (API keys)
- ✅ `__pycache__/` (Python cache)
- ✅ `venv/` (virtual environment)
- ✅ `*.log` (log files)
- ✅ Data files (optional)

---

## 📝 Good Commit Messages

Good examples:
```bash
git commit -m "Add Docker support with ngrok integration"
git commit -m "Fix: Image validation error in HumanMessage"
git commit -m "Update: Switch to gemini-2.5-flash for better performance"
git commit -m "Docs: Add comprehensive deployment guide"
```

Bad examples:
```bash
git commit -m "update"
git commit -m "fix bug"
git commit -m "changes"
```

---

## 🌟 Make Repository Look Professional

### Add Topics

On GitHub repository page:
1. Click ⚙️ next to "About"
2. Add topics: `ai`, `medical`, `langchain`, `streamlit`, `docker`, `rag`, `gemini`, `cohere`
3. Save

### Add Description

```
AI-powered medical assistant with RAG, vision analysis, and multi-agent workflow. Built with LangChain, Streamlit, and Gemini 2.5 Flash.
```

### Add a Nice README Badge

Add to top of README.md:
```markdown
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Docker](https://img.shields.io/badge/docker-ready-brightgreen.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
```

---

## 🚀 After Pushing

Your repository will be at:
```
https://github.com/YOUR_USERNAME/Medical-agent
```

You can now:
- ✅ Share with others
- ✅ Deploy to cloud platforms (Railway, Render, etc.)
- ✅ Collaborate with team
- ✅ Track issues and improvements
- ✅ Accept contributions

---

## 🔗 Quick Commands Reference

```bash
# Clone (to download on another machine)
git clone https://github.com/YOUR_USERNAME/Medical-agent.git

# Pull latest changes
git pull

# Create new branch
git checkout -b feature-name

# Switch branches
git checkout main

# View history
git log --oneline

# Undo changes (careful!)
git reset --hard HEAD

# View remote
git remote -v
```

---

**🎉 Your project is now on GitHub!**

