#!/usr/bin/env bash

# Stop the script if any command fails
set -e

# Retrieve the project path
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Go to the project root directory
cd "$PROJECT_ROOT"

# Create a virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate the virtual environment
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
python3 -m pip install -r requirements.txt

# Run MarketPulse
echo "Starting MarketPulse..."
python3 -m src.app.main