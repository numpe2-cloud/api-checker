# API Checker

Python script that checks availability of multiple API endpoints with retry logic.

## What it does
- Sends HTTP requests to a list of URLs
- Retries up to 3 times if the endpoint fails
- Handles timeouts, connection errors and HTTP errors
- Prints a summary of available and unavailable endpoints

## How to run
pip install requests

python api_checker.py

