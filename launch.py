#!/usr/bin/env python3
import os
import sys
import subprocess

def main():
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Path to the virtual environment's Python executable
    venv_python = os.path.join(script_dir, 'venv', 'bin', 'python')
    
    # Path to main.py
    main_script = os.path.join(script_dir, 'main.py')
    
    # Check if virtual environment exists
    if not os.path.exists(venv_python):
        print("Virtual environment not found. Please run: python -m venv venv")
        print("Then install dependencies: pip install kivy kivymd numpy plyer")
        return
    
    # Run the main script with the virtual environment's Python
    try:
        subprocess.run([venv_python, main_script], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running the application: {e}")
    except KeyboardInterrupt:
        print("\nApplication stopped by user")

if __name__ == "__main__":
    main() 