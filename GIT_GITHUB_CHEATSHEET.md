# Git + GitHub Cheat Sheet (for Beginners)

A simple reference for uploading ANY project to GitHub by yourself.

---

## The idea

```
Your computer  →  Git (saves versions)  →  GitHub (online, shareable)
```

- **Git** = a tool on your computer that tracks your files.
- **GitHub** = the website that stores and shares your code.

---

## Uploading a NEW project (one-time setup)

### Step 1 — Create an empty repo on github.com
- Click **+** → **New repository**
- Name it, keep **Public**
- Tick **nothing** (no README, no .gitignore, no license)
- Click **Create repository** and copy the URL (ends in `.git`)

### Step 2 — Open a terminal inside your project folder
In VS Code: **Terminal → New Terminal**

### Step 3 — Run these commands one by one
```
git init
```
Starts Git in this folder (once per project).

```
git add -A
```
Picks up ALL your files for the next save.

```
git commit -m "First version of my project"
```
Saves a snapshot. The quoted text is your note.

```
git branch -M main
```
Names the main branch "main".

```
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
```
Connects your folder to your GitHub repo (paste YOUR url).

```
git push -u origin main
```
Uploads everything to GitHub. (May ask you to sign in the first time.)

---

## Updating a project you already uploaded (the daily routine)

Only 3 commands — no init/remote again:
```
git add -A
git commit -m "describe what you changed"
git push
```

Remember the order: **Add → Commit → Push**
(Pick up files → Save snapshot → Send online)

---

## Useful check commands (safe, just show info)
```
git status          # what has changed / what is staged
git log --oneline   # list of your saved commits
git remote -v       # which GitHub repo this folder is linked to
```

---

## Common issues

**It asks for a password when pushing:**
GitHub does NOT accept your normal password. Use a **Personal Access Token**:
github.com → Settings → Developer settings → Personal access tokens → Tokens (classic)
→ Generate new token → tick `repo` → copy it → paste it as the password.
(Save the token in a note; GitHub shows it only once.)

**"remote origin already exists":**
You already linked a repo. To change it:
```
git remote set-url origin https://github.com/YOUR-USERNAME/NEW-REPO.git
```

**You want to see what will upload before pushing:**
```
git status
```
Files in red/green will upload; files listed in `.gitignore` will not.

---

## What is `.gitignore`?
A file that lists things you do NOT want on GitHub (like database files,
system files, or large data). Git skips anything listed there.
