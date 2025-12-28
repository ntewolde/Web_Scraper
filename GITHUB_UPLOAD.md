# Uploading to GitHub

Your repository is ready to upload! Follow these steps:

## Option 1: Using GitHub CLI (if installed)

```powershell
# Create a new repository on GitHub
gh repo create Web_Scraper --public --source=. --remote=origin --push
```

## Option 2: Using GitHub Web Interface

### Step 1: Create a New Repository on GitHub

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right, then select **"New repository"**
3. Fill in the details:
   - **Repository name**: `Web_Scraper` (or your preferred name)
   - **Description**: "Web scraper for extracting contact information with geographic filtering"
   - **Visibility**: Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
4. Click **"Create repository"**

### Step 2: Connect Your Local Repository

After creating the repository, GitHub will show you commands. Use these:

```powershell
cd C:\Users\nahom\VS_Code_Files\Web_Scraper

# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/Web_Scraper.git

# Rename branch to main if needed (GitHub uses 'main' by default)
git branch -M main

# Push your code
git push -u origin main
```

### Step 3: Verify Upload

1. Refresh your GitHub repository page
2. You should see all your files uploaded
3. The README.md will automatically display on the repository homepage

## Option 3: Using GitHub Desktop

1. Download and install [GitHub Desktop](https://desktop.github.com/)
2. Open GitHub Desktop
3. Click **File > Add Local Repository**
4. Navigate to `C:\Users\nahom\VS_Code_Files\Web_Scraper`
5. Click **Publish repository** button
6. Choose visibility and click **Publish**

## Current Repository Status

✅ Git repository initialized
✅ All files committed
✅ .gitignore configured
✅ LICENSE added
✅ Ready to push

## Next Steps After Upload

1. **Add a repository description** on GitHub
2. **Add topics/tags** like: `web-scraper`, `python`, `data-extraction`, `marketing`
3. **Consider adding**:
   - Issues template
   - Pull request template
   - Contributing guidelines (if open source)

## Troubleshooting

**Authentication Issues?**
- Use GitHub Personal Access Token instead of password
- Or use SSH keys: `git remote set-url origin git@github.com:USERNAME/Web_Scraper.git`

**Push Rejected?**
- If repository was initialized with files, you may need to pull first:
  ```powershell
  git pull origin main --allow-unrelated-histories
  git push -u origin main
  ```

**Need to update later?**
```powershell
git add .
git commit -m "Your commit message"
git push
```

