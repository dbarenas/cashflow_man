#!/bin/bash
set -e
echo "Installing dependencies..."
pip install -r ../requirements.txt

echo "Running tests..."
export PYTHONPATH=$(pwd)/..
pytest ../tests/

echo "Running security check..."
./security_check.sh

echo "Starting Cash Flow OS local server..."
cd ../domains/d5_visualization
uvicorn app:app --reload
