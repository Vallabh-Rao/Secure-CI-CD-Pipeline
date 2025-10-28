# Setup Guide

## Prerequisites

- GitHub account
- Git installed
- Python 3.11+

## Steps

1. **Fork/Clone Repository**
2. **Enable Security Features**
   - Settings → Code security → Enable all
3. **Configure Branch Protection**
   - Settings → Branches → Add rule
4. **Push Code**
   - Workflows run automatically
5. **Monitor Results**
   - Actions tab: Workflow runs
   - Security tab: Findings

## Verification

- ✅ Actions workflows pass
- ✅ Security features active
- ✅ 0 vulnerabilities detected
```

---

## **STEP 10: Update .gitignore (2 min)**

**Edit `.gitignore` (already exists), add these lines:**
```
# Python
__pycache__/
*.pyc
venv/
env/
.Python

# Security
.env
*.log
*.sarif

# Node
node_modules/

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db