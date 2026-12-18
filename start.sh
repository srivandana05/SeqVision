#!/bin/bash

echo "======================================"
echo "SeqVision - Starting Application"
echo "======================================"
echo ""

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt --quiet

echo ""
echo "======================================"
echo "Starting Flask server..."
echo "======================================"
echo ""

python app.py