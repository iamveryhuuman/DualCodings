#!/bin/bash

# Git Post-Commit Hook for Project Brain
# Updates the context snapshot with the latest commit message

COMMIT_MSG=$(git log -1 --pretty=%B)
PYTHON_BIN=$(which python3)

if [ -f "./.context/ctx.py" ]; then
    $PYTHON_BIN ./.context/ctx.py checkpoint "Git Commit: $COMMIT_MSG"
fi
