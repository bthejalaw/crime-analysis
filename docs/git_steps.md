# Git and GitHub steps

## 1. Build the history locally (inside the project folder)
```bash
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
./setup_git.sh        # initial commit + 9 commits on `dev`, merged into `main` (merge commit)
```
Check it: `git log --oneline --graph --all`

## 2. Push to GitHub
1. Create an empty repository on github.com (no README), e.g. `crime-analysis`.
2. Then:
```bash
git remote add origin https://github.com/<your-username>/crime-analysis.git
git push -u origin main
git push origin dev
```
3. Submit the repository link.
