# Git & GitHub Commands for VS Code

A practical reference for managing projects using Git and GitHub through the VS Code terminal (Windows PowerShell).

## 1. Initial Git Setup (One-Time)

Configure your Git identity:

```bash
git config --global user.name "Yash Sahare"
git config --global user.email "YOUR_GITHUB_EMAIL"
```

## 2. Push a New VS Code Project to GitHub

Open the VS Code terminal inside your project directory.

```bash
# Initialize Git
git init

# Stage all project files
git add .

# Create initial commit
git commit -m "Initial commit"

# Rename branch to main
git branch -M main

# Connect GitHub repository
git remote add origin https://github.com/yashsahare05/REPOSITORY_NAME.git

# Push to GitHub
git push -u origin main
```

## 3. Update an Existing GitHub Project

Use these commands whenever you make changes to your code.

```bash
# Stage all changes
git add .

# Commit changes
git commit -m "Updated project"

# Push changes
git push
```

## 4. Essential Git Commands

| Command | Purpose |
|---|---|
| `git status` | Check modified files |
| `git add .` | Stage all changes |
| `git add filename` | Stage a specific file |
| `git commit -m "message"` | Commit changes |
| `git push` | Upload changes |
| `git pull` | Download and integrate changes |
| `git log --oneline` | View commit history |
| `git branch` | List branches |
| `git switch -c dev` | Create and switch to a branch |
| `git remote -v` | View remote repositories |
| `git clone URL` | Clone a repository |
| `git diff` | View unstaged changes |

## 5. Clone an Existing GitHub Project

```bash
git clone https://github.com/USERNAME/REPOSITORY.git

# Enter project directory
cd REPOSITORY

# Open in VS Code
code .
```

## 6. Recommended .gitignore

Create a `.gitignore` file in your project root.

```gitignore
# VS Code
.vscode/

# Python
__pycache__/
*.pyc
venv/
.env

# Node.js
node_modules/
dist/
build/

# Executables
*.exe
*.dll

# System files
.DS_Store
Thumbs.db
```

**Note:** Customize `.gitignore` according to your project. Do not ignore `.vscode/` if your team needs to share workspace settings or debugging configurations.

## 7. Everyday Git Workflow

The four commands you'll use most frequently:

```bash
git status
git add .
git commit -m "Updated project"
git push
```

Workflow:

1. Write or modify code.
2. Check changes using `git status`.
3. Stage changes using `git add .`.
4. Save a snapshot using `git commit`.
5. Upload changes using `git push`.

## 8. Important Notes

- Never upload API keys, passwords, or private credentials.
- Never commit `.env` files.
- Always check `git status` before committing.
- Write meaningful commit messages.
- Pull remote changes before working when collaborating with others.
- Use branches for developing new features.

---

**Git & GitHub Quick Reference**

Git: Version control system  
GitHub: Cloud-based Git repository hosting  
VS Code: Development environment

**Author:** Yash Sahare  
**GitHub:** github.com/yashsahare05