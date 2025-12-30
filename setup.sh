#!/bin/bash

# Create venv if not exists
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "Created virtual environment .venv/"
fi

# Activate it
source venv/bin/activate
# source venv/bin/activate
echo "Activated virtual environment."

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt