"""Wrapper script to run the Todo Console Application.

This script adds the project root to the Python path and runs the main application.
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import and run the main application
from src.todo_app import main

if __name__ == "__main__":
    main()
