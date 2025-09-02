#!/usr/bin/env python3
"""
WSGI entry point for Health Assistant Flask Application
Production deployment entry point for Render
"""

# Import the existing Flask app from app.py
from app import app

# For Render and other production platforms
if __name__ == "__main__":
    app.run()
