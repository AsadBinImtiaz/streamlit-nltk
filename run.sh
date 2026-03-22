#!/bin/bash

# NLP Toolkit - Quick Start Script

echo "🔤 NLP Toolkit - Starting Application"
echo "======================================"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo " Virtual environment not found. Creating one..."
    python3 -m venv .venv
    echo " Virtual environment created"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install requirements
echo ""
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Download NLTK data
echo ""
echo "Setting up NLTK data..."
python setup_nltk.py

# Run Streamlit
echo ""
echo "======================================"
echo " Starting Streamlit application..."
echo "======================================"
echo ""
streamlit run app.py
