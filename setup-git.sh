#!/bin/bash
# setup-git.sh
# Script to initialize the SRE showcase repository for GitHub

set -e  # Exit on any error

echo "Setting up SRE On-Call Showcase repository for GitHub..."

# Navigate to the project directory
cd /home/tundedamian/JOB/sre-oncall-showcase

# Initialize git repository
git init

# Create .gitignore file
cat > .gitignore << EOF
# Environment specific
.env
config.json
*.local

# OS generated files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# IDE specific
.vscode/
.idea/
*.swp
*.swo

# Build outputs
dist/
build/
node_modules/
__pycache__/
*.pyc
EOF

# Add all files to the repository
git add .

# Create initial commit
git commit -m "Initial commit: SRE On-Call Operations & Incident Management Showcase

This repository demonstrates expertise in Site Reliability Engineering practices,
particularly in maintaining 24/7 service reliability through effective on-call
rotations and incident response."

echo "Repository setup complete!"
echo ""
echo "To push to GitHub, follow these steps:"
echo "1. Create a new repository on GitHub (do not add README, .gitignore, or license)"
echo "2. Add the remote origin:"
echo "   git remote add origin <your-github-repo-url>"
echo "3. Push the repository:"
echo "   git push -u origin main"
echo ""
echo "Your SRE expertise showcase is ready to be published on GitHub!"