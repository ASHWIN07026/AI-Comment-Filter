#!/bin/bash
# AI Comment Filter - Linux/Mac Startup Script

echo "================================="
echo "AI-Powered Comment Filter Setup"
echo "================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found. Please install Python 3.8+"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r backend/requirements.txt

# Train model
echo "Training model..."
python train_model.py

# Start Flask app
echo ""
echo "================================="
echo "Starting Flask server..."
echo "================================="
echo "Access the app at: http://localhost:5000"
echo "Admin panel at: http://localhost:5000/admin"
echo ""

cd backend
python app.py
