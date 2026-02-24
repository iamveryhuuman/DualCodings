#!/bin/bash

# Project Brain Setup Script
# Run this on your Linux Home Server

echo "🧠 Initializing Project Brain..."

# 1. Create Projects directory if it doesn't exist
mkdir -p projects

# 2. Ask for media paths
read -p "Enter the full path to your Media folder (default: /mnt/media): " MEDIA_PATH
MEDIA_PATH=${MEDIA_PATH:-/mnt/media}

read -p "Enter the full path to your Server Config folder (default: /etc/opt): " CONFIG_PATH
CONFIG_PATH=${CONFIG_PATH:-/etc/opt}

# 3. Create .env file for Docker Compose
echo "MEDIA_PATH=$MEDIA_PATH" > .env
echo "CONFIG_PATH=$CONFIG_PATH" >> .env

# 4. Install ctx command locally
echo "🔧 Installing 'ctx' command..."
chmod +x .context/ctx.py
# Create a local bin if it doesn't exist
mkdir -p $HOME/.local/bin
ln -sf $(pwd)/.context/ctx.py $HOME/.local/bin/ctx

# 5. Initialize Git and Hooks if in a git repo
if [ -d ".git" ]; then
    echo "⚓ Setting up Git hooks..."
    cp .context/post-commit.sh .git/hooks/post-commit
    chmod +x .git/hooks/post-commit
fi

# 6. Pull and Start the container
echo "🚀 Starting Docker container..."
docker-compose up -d

echo "✅ Project Brain is alive!"
echo "You can now connect via VS Code Remote, SSH, or any AI CLI."
echo "Context is stored in .context/"
