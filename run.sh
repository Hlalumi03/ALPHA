#!/bin/bash
# Quick start script for Windows PowerShell

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Initialize database
echo "Initializing database..."
python database_utils.py create

# Run the application
echo "Starting the application..."
uvicorn main:app --reload
