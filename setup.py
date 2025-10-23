#!/usr/bin/env python3
"""
Setup script to install dependencies and run the spelling TTS converter
"""

import subprocess
import sys
import os
from pathlib import Path

def install_requirements():
    """Install required packages in virtual environment."""
    print("Setting up virtual environment and installing packages...")
    try:
        # Create virtual environment
        subprocess.check_call([sys.executable, '-m', 'venv', 'venv'])

        # Install packages in venv
        venv_pip = 'venv/bin/pip' if sys.platform != 'win32' else 'venv\\Scripts\\pip.exe'
        subprocess.check_call([venv_pip, 'install', '-r', 'requirements.txt'])
        print("✓ Dependencies installed successfully in virtual environment")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        print("Try manually: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt")
        return False

def run_converter():
    """Run the spelling TTS converter."""
    print("\nRunning spelling TTS converter...")
    try:
        # Use virtual environment Python
        venv_python = 'venv/bin/python' if sys.platform != 'win32' else 'venv\\Scripts\\python.exe'
        subprocess.check_call([venv_python, 'scripts/spelling_to_tts.py'])
        print("✓ Conversion completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error running converter: {e}")
        print("Try manually: source venv/bin/activate && python scripts/spelling_to_tts.py")
        return False

def main():
    """Main setup function."""
    print("Spelling List TTS Converter Setup")
    print("=" * 40)

    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)

    # Install dependencies
    if not install_requirements():
        print("Setup failed. Please install dependencies manually:")
        print("pip install PyPDF2 gTTS requests")
        return 1

    # Run converter
    if not run_converter():
        print("Conversion failed. You can run it manually with:")
        print("python scripts/spelling_to_tts.py")
        return 1

    print("\n✓ Setup completed successfully!")
    print(f"✓ MP3 files are available in the 'output' directory")

    return 0

if __name__ == "__main__":
    sys.exit(main())