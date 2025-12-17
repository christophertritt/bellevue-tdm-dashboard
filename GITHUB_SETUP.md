# Setting Up Your GitHub Repository

Follow these steps to create and configure your GitHub repository for the Bellevue TDM Dashboard.

## Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Repository name: `bellevue-tdm-dashboard`
3. Description: `Interactive visualization tool for City of Bellevue Transportation Demand Management data`
4. Choose visibility:
   - **Public** (recommended for open data projects)
   - **Private** (if you need to control access)
5. ✅ Add a README file: **Uncheck** (we already have one)
6. ✅ Add .gitignore: **Uncheck** (we already have one)
7. ✅ Choose a license: **Uncheck** (we already have MIT License)
8. Click **Create repository**

## Step 2: Initialize Local Repository

Open terminal in the `bellevue-tdm-dashboard` folder and run:

```bash
# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Bellevue TDM Dashboard v1.0.0"

# Add remote repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/bellevue-tdm-dashboard.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Configure Repository Settings

### General Settings
1. Go to: `Settings` → `General`
2. Features to enable:
   - ✅ Issues
   - ✅ Projects (optional)
   - ✅ Discussions (recommended)
   - ✅ Wiki (optional)

### Branch Protection
1. Go to: `Settings` → `Branches`
2. Add rule for `main` branch:
   - ✅ Require pull request reviews before merging
   - ✅ Require status checks to pass before merging
   - ✅ Include administrators (optional)

### Topics
1. Go to repository homepage
2. Click ⚙️ next to "About"
3. Add topics:
   - `transportation`
   - `data-visualization`
   - `streamlit`
   - `python`
   - `urban-planning`
   - `tdm`
   - `dashboard`
   - `plotly`

### GitHub Pages (Optional)
If you want to host documentation:
1. Go to: `Settings` → `Pages`
2. Source: `Deploy from a branch`
3. Branch: `main` / `docs`
4. Click **Save**

## Step 4: Add Collaborators (Optional)

1. Go to: `Settings` → `Collaborators`
2. Click **Add people**
3. Enter GitHub username or email
4. Choose permission level:
   - **Read**: View only
   - **Write**: Can push to repository
   - **Admin**: Full access

## Step 5: Set Up GitHub Actions (Already Configured)

The `.github/workflows/ci.yml` file is already set up for:
- ✅ Python syntax checking
- ✅ Dependency installation testing
- ✅ Data file validation
- ✅ Streamlit app loading test
- ✅ Code linting

Actions will run automatically on:
- Push to `main` or `develop` branches
- Pull requests to `main`

## Step 6: Create Initial Release

1. Go to: `Code` → `Releases`
2. Click **Create a new release**
3. Tag version: `v1.0.0`
4. Release title: `Bellevue TDM Dashboard v1.0.0`
5. Description:
```markdown
## 🎉 Initial Release

First public release of the Bellevue TDM Dashboard!

### Features
- 36 interactive charts
- 7 dataset categories
- Time series analysis (2010-2024)
- Regional comparisons
- Data export (JSON/CSV)
- Comprehensive documentation

### Installation
```bash
pip install -r requirements.txt
streamlit run tdm_visualization_app.py
```

### Data Sources
- U.S. Census American Community Survey
- Washington State CTR Program

See [README.md](README.md) for full documentation.
```
6. Click **Publish release**

## Step 7: Update README with Your Username

Replace placeholders in `README_FOR_GITHUB.md`:

1. Change `YOUR_USERNAME` to your GitHub username
2. Add your name/organization in "Maintained by" section
3. Rename `README_FOR_GITHUB.md` to `README.md` (backup old one first)

```bash
# Backup original
mv README.md README_TECHNICAL.md

# Use GitHub version
mv README_FOR_GITHUB.md README.md

# Commit changes
git add .
git commit -m "Update README with GitHub-specific content"
git push
```

## Step 8: Enable Discussions (Recommended)

1. Go to: `Settings` → `General` → `Features`
2. Check ✅ **Discussions**
3. Go to `Discussions` tab
4. Create welcome discussion
5. Set up categories:
   - 💡 Ideas
   - 🙏 Q&A
   - 📢 Announcements
   - 💬 General

## Step 9: Add Social Preview

1. Go to repository homepage
2. Click ⚙️ next to "About"
3. Upload social preview image (1280x640px recommended)
   - Create screenshot of dashboard
   - Or use project logo

## Step 10: Create Project Board (Optional)

1. Go to: `Projects` → `New project`
2. Choose template: **Basic kanban**
3. Name: "Bellevue TDM Dashboard Roadmap"
4. Add columns:
   - 📋 Backlog
   - 🏗️ In Progress
   - ✅ Done
5. Add issues from roadmap in CHANGELOG.md

## Common Git Commands

### Daily Workflow
```bash
# Pull latest changes
git pull origin main

# Create feature branch
git checkout -b feature/new-chart-type

# Make changes, then:
git add .
git commit -m "Add new chart type for VMT analysis"
git push origin feature/new-chart-type

# Create pull request on GitHub
```

### Release Workflow
```bash
# Update version numbers
# Update CHANGELOG.md
git add .
git commit -m "Bump version to 1.1.0"
git tag -a v1.1.0 -m "Release version 1.1.0"
git push origin main --tags
```

## Troubleshooting

### Authentication Issues
If you have trouble pushing:
```bash
# Use personal access token
# Go to: Settings → Developer settings → Personal access tokens
# Generate new token with 'repo' scope
# Use token as password when prompted
```

Or set up SSH keys:
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub
# Go to: Settings → SSH and GPG keys → New SSH key
# Paste contents of ~/.ssh/id_ed25519.pub

# Change remote to SSH
git remote set-url origin git@github.com:YOUR_USERNAME/bellevue-tdm-dashboard.git
```

### Large Files
If data file is too large:
```bash
# Install Git LFS
git lfs install

# Track large file
git lfs track "*.json"

# Add .gitattributes
git add .gitattributes
git commit -m "Configure Git LFS"
```

## Additional Resources

- [GitHub Docs](https://docs.github.com)
- [Streamlit Community](https://discuss.streamlit.io/)
- [Git Documentation](https://git-scm.com/doc)

## Next Steps

1. ✅ Create repository
2. ✅ Push initial commit
3. ✅ Configure settings
4. ✅ Create first release
5. ✅ Share with collaborators
6. 📢 Announce on social media
7. 📊 Monitor usage and feedback
8. 🔄 Iterate and improve

---

**Questions?** Open an issue or discussion on GitHub!
