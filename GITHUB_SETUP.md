# GitHub Setup Guide

This guide will help you push SPY-AGENT to GitHub.

## Initial Setup

### 1. Create a New Repository on GitHub
1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right, then "New repository"
3. Name it: `spy-agent-deepfake-detection` (or your preferred name)
4. Choose Public or Private
5. **Do NOT** initialize with README, .gitignore, or license (we already have these)
6. Click "Create repository"

### 2. Initialize Git (if not already done)

```bash
# Navigate to project directory
cd "Agentic AI Agent - Deepfake Detection"

# Initialize git repository (if not already initialized)
git init

# Add all files
git add .

# Make initial commit
git commit -m "Initial commit: SPY-AGENT Deepfake Detection System"
```

### 3. Connect to GitHub and Push

```bash
# Add remote repository
git remote add origin https://github.com/Suhana-Pendhari/spy-agent-agentic-ai-system.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## What Gets Pushed

The following files and folders will be pushed:
- ✅ All source code (`app.py`, `agents/`, `static/`)
- ✅ Configuration files (`requirements.txt`, `.gitignore`, etc.)
- ✅ Documentation (`README.md`, `LICENSE`, `CONTRIBUTING.md`)
- ✅ GitHub templates (`.github/`)

The following will **NOT** be pushed (excluded by `.gitignore`):
- ❌ `uploads/` folder (user-uploaded videos)
- ❌ `results/` folder (analysis results)
- ❌ `venv/` or `env/` (virtual environment)
- ❌ `__pycache__/` (Python cache)
- ❌ `*.log` files (log files)
- ❌ `memory.json` (runtime memory data)

## After Pushing

1. Go to your repository on GitHub
2. Verify all files are present
3. Check that the README displays correctly
4. Consider adding:
   - Repository description
   - Topics/tags (e.g., `deepfake`, `ai`, `flask`, `opencv`, `agentic-ai`)
   - A repository image/logo (optional)

## Updating the Repository

When you make changes:

```bash
# Check status
git status

# Add changed files
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Troubleshooting

**"Repository not found" error:**
- Check that the remote URL is correct
- Verify you have push access to the repository

**"Large file" warning:**
- Make sure `uploads/` and `results/` are in `.gitignore`
- If you accidentally committed large files, use `git rm --cached` to remove them

**Authentication issues:**
- Use GitHub Personal Access Token or SSH keys
- See GitHub documentation for authentication setup

## Repository Settings Recommendations

1. **Settings → General → Features:**
   - Enable Issues
   - Enable Discussions (optional)
   - Enable Wiki (optional)

2. **Settings → Pages:**
   - Can enable GitHub Pages if you want to host documentation

3. **Settings → Actions:**
   - Can set up CI/CD workflows later

---

Happy coding! 🚀

