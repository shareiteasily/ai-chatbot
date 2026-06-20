# Git Remote Info

Reference file for this project's Git repository and remote configuration.

## Remote Repository

| Setting | Value |
| --- | --- |
| Remote name | `origin` |
| Remote URL (HTTPS) | `https://github.com/shareiteasily/ai-chatbot.git` |
| Remote URL (SSH) | `git@github.com:shareiteasily/ai-chatbot.git` |
| Upstream branch | `origin/main` |

> Replace `<your-username>` and `<your-repo-name>` with your actual GitHub details after creating the remote repository.

## Git User Identity

Set once before your first commit:

```powershell
git config --global user.name "Prashant Kumar"
git config --global user.email "shareiteasily@gmail.com"
```

## One-Time Remote Setup

After creating a repository on GitHub/GitLab, run:

```powershell
# Add remote
git remote add origin https://github.com/shareiteasily/ai-chatbot.git

# Verify remote
git remote -v

# Rename branch to main (optional but recommended)
git branch -M main

# Set upstream tracking
git push -u origin main
```

## Common Git Commands

```powershell
# Check status
git status

# Stage all changes
git add .

# Commit
git commit -m "Your commit message"

# Push to remote
git push

# Pull latest changes
git pull

# View remotes
git remote -v

# View current branch and tracking info
git branch -vv
```

## Current Remote Status

```
Remote configured : No
Upstream tracking : Not set
Last push         : N/A
```

Update the **Remote Repository** section above once your remote URL is known.
