#!/bin/bash

# Quick start script for Streamlit app
# This script helps you run the Streamlit app locally

echo "🚀 Starting Streamlit App..."
echo ""

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null
then
    echo "⚠️  Streamlit is not installed. Installing dependencies..."
    pip install -e ".[dev]"
    echo ""
fi

# Run the Streamlit app
echo "📊 Launching Streamlit app at http://localhost:8501"
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
streamlit run src/app.py

