#!/bin/bash

# Linear Algebra Visualization - Web App Launcher

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║          Linear Algebra Visualization Tool - Web              ║"
echo "║                                                               ║"
echo "║           Inspired by 3Blue1Brown's Essence of LA             ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    exit 1
fi

# Check if Flask is installed
python3 -c "import flask" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing Flask..."
    pip3 install flask matplotlib numpy
fi

echo "Starting web server..."
echo "Open http://localhost:5000 in your browser"
echo "Press Ctrl+C to stop the server"
echo ""

python3 web_app.py
