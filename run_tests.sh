#!/bin/bash

#bash run_tests.sh [browser]

BROWSER=${1:-chrome}

echo "======================================="
echo "Running nopCommerce Automation Tests"
echo "Browser: $BROWSER"
echo "======================================="

# Activate virtual environment (adjusted for your .venv folder)
if [ -f ".venv/Scripts/activate" ]; then
    source .venv/Scripts/activate
elif [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate
else
    echo "ERROR: Virtual environment not found at .venv/Scripts/activate or .venv/bin/activate"
    exit 1
fi

# Create reports folder
mkdir -p Reports

# Run Sanity Tests
echo "Running SANITY tests..."
pytest -v -m sanity --browser $BROWSER --html=Reports/sanity_report_$(date +%Y%m%d_%H%M%S).html

# Run Regression Tests
echo "Running REGRESSION tests..."
pytest -v -m regression --browser $BROWSER --html=Reports/regression_report_$(date +%Y%m%d_%H%M%S).html

echo "======================================="
echo "All tests completed."
echo "Reports are in the ./Reports folder."
echo "======================================="