# Ultra One-Shot Deployment Script
# This script will:
# 1. Check for Git. If missing, it installs Portable Git automatically.
# 2. Initialize the repo.
# 3. Commit all files.
# 4. Prompt you to create the GitHub repo and push.

$ErrorActionPreference = "Stop"

Write-Host "🚀 Starting Ultra Deployment..." -ForegroundColor Cyan

# 1. Check Git
try {
    git --version
    Write-Host "✅ Git is already installed." -ForegroundColor Green
} catch {
    Write-Host "⚠️ Git not found. Installing Portable Git..." -ForegroundColor Yellow
    
    # Download Portable Git (MiniGit)
    $gitUrl = "https://github.com/git-for-windows/git/releases/download/v2.43.0.windows.1/MinGit-2.43.0-64-bit.zip"
    $gitZip = "git.zip"
    $gitDir = "$PSScriptRoot\git_portable"
    
    Invoke-WebRequest -Uri $gitUrl -OutFile $gitZip
    Expand-Archive -Path $gitZip -DestinationPath $gitDir -Force
    
    # Add to Path for this session
    $env:Path += ";$gitDir\cmd"
    
    Write-Host "✅ Portable Git installed temporarily." -ForegroundColor Green
}

# 2. Initialize Repo
if (-not (Test-Path ".git")) {
    git init
    git add .
    git commit -m "Initial commit: School Chatbot"
    Write-Host "✅ Repository initialized and files committed." -ForegroundColor Green
} else {
    Write-Host "ℹ️ Repository already exists." -ForegroundColor Gray
}

# 3. GitHub Instructions
Write-Host "`n🛑 ACTION REQUIRED 🛑" -ForegroundColor Red
Write-Host "I cannot create the remote repo without your password."
Write-Host "1. Go to https://github.com/new"
Write-Host "2. Create a repo named 'school-faq-whatsapp-bot-v2'"
Write-Host "3. Copy the HTTPS URL (e.g., https://github.com/username/repo.git)"
Write-Host "4. Paste it below:"

$repoUrl = Read-Host "Enter GitHub Repo URL"

if ($repoUrl) {
    git remote add origin $repoUrl
    git branch -M main
    git push -u origin main
    Write-Host "`n✅ SUCCESS! Code pushed to GitHub." -ForegroundColor Green
    Write-Host "Now go to Streamlit Cloud and deploy this repo."
} else {
    Write-Host "❌ No URL provided. Skipping push."
}

Pause
