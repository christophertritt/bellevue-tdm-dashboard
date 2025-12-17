#!/bin/bash

# Bellevue TDM Dashboard - GitHub Repository Setup Script
# This script automates the initial git setup and provides instructions for GitHub

set -e  # Exit on error

echo "🚀 Bellevue TDM Dashboard - GitHub Setup"
echo "========================================"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first:"
    echo "   - macOS: brew install git"
    echo "   - Ubuntu: sudo apt install git"
    echo "   - Windows: https://git-scm.com/download/win"
    exit 1
fi

echo "✅ Git is installed"

# Check if already a git repository
if [ -d ".git" ]; then
    echo "⚠️  This directory is already a git repository"
    read -p "Do you want to reinitialize? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "Exiting..."
        exit 0
    fi
    rm -rf .git
fi

# Get GitHub username
echo ""
read -p "Enter your GitHub username: " github_username

if [ -z "$github_username" ]; then
    echo "❌ GitHub username is required"
    exit 1
fi

# Get repository name (default: bellevue-tdm-dashboard)
echo ""
read -p "Enter repository name [bellevue-tdm-dashboard]: " repo_name
repo_name=${repo_name:-bellevue-tdm-dashboard}

# Initialize git repository
echo ""
echo "📁 Initializing git repository..."
git init

# Configure git (if not already configured)
if [ -z "$(git config user.name)" ]; then
    read -p "Enter your name for git commits: " git_name
    git config user.name "$git_name"
fi

if [ -z "$(git config user.email)" ]; then
    read -p "Enter your email for git commits: " git_email
    git config user.email "$git_email"
fi

echo "✅ Git configured"

# Add all files
echo ""
echo "📦 Adding files to git..."
git add .

# Create initial commit
echo ""
echo "💾 Creating initial commit..."
git commit -m "Initial commit: Bellevue TDM Dashboard v1.0.0

- 36 interactive charts
- 7 dataset categories  
- ACS and CTR data (2010-2024)
- Regional comparisons
- Data export capabilities
- Comprehensive documentation"

# Set main branch
git branch -M main

# Add remote
echo ""
echo "🔗 Adding remote repository..."
git remote add origin "https://github.com/${github_username}/${repo_name}.git"

echo ""
echo "✅ Git repository initialized successfully!"
echo ""
echo "📋 Next Steps:"
echo "============="
echo ""
echo "1. Create the repository on GitHub:"
echo "   → Go to: https://github.com/new"
echo "   → Repository name: ${repo_name}"
echo "   → Description: Interactive visualization tool for Bellevue TDM data"
echo "   → Visibility: Public (recommended)"
echo "   → ❌ Do NOT initialize with README, .gitignore, or license"
echo "   → Click 'Create repository'"
echo ""
echo "2. Push your code to GitHub:"
echo "   → Run: git push -u origin main"
echo ""
echo "3. Configure repository settings:"
echo "   → See GITHUB_SETUP.md for detailed instructions"
echo ""
echo "4. Create first release:"
echo "   → Go to: https://github.com/${github_username}/${repo_name}/releases/new"
echo "   → Tag: v1.0.0"
echo "   → Title: Bellevue TDM Dashboard v1.0.0"
echo ""
echo "🎉 Your repository is ready to push!"
echo ""
echo "Repository URL: https://github.com/${github_username}/${repo_name}"
echo ""

# Offer to open GitHub
read -p "Open GitHub in your browser to create the repository? (Y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Nn]$ ]]; then
    # Try different methods to open browser
    if command -v xdg-open &> /dev/null; then
        xdg-open "https://github.com/new" 2>/dev/null
    elif command -v open &> /dev/null; then
        open "https://github.com/new"
    elif command -v start &> /dev/null; then
        start "https://github.com/new"
    else
        echo "Please open this URL manually: https://github.com/new"
    fi
fi

echo ""
echo "ℹ️  Need help? Check GITHUB_SETUP.md for detailed instructions"
echo ""
