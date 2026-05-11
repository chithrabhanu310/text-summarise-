#!/usr/bin/env python
"""
Quick Start Guide for Text Summarizer API
This script helps you set up and test the application
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print(f"{'='*60}")
    print(f"Running: {command}\n")
    
    result = subprocess.run(command, shell=True)
    if result.returncode != 0:
        print(f"\n❌ Error: {description} failed!")
        return False
    print(f"\n✅ {description} completed!")
    return True

def main():
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "Text Summarizer API - Setup Guide" + " " * 11 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # Check Python version
    print(f"\nPython Version: {sys.version}")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    # Detect OS
    os_type = platform.system()
    print(f"Operating System: {os_type}")
    
    # Step 1: Create virtual environment
    venv_path = "venv"
    if os.path.exists(venv_path):
        print(f"\n✅ Virtual environment already exists at {venv_path}")
    else:
        if not run_command(f"python -m venv {venv_path}", "Create Virtual Environment"):
            sys.exit(1)
    
    # Step 2: Activate virtual environment and install packages
    if os_type == "Windows":
        activate_cmd = f"{venv_path}\\Scripts\\activate.bat && "
    else:
        activate_cmd = f"source {venv_path}/bin/activate && "
    
    if not run_command(f"{activate_cmd}pip install --upgrade pip", "Upgrade pip"):
        sys.exit(1)
    
    if not run_command(f"{activate_cmd}pip install -r requirements.txt", "Install Requirements"):
        sys.exit(1)
    
    # Step 3: Display next steps
    print(f"\n{'='*60}")
    print("✅ Setup Complete!")
    print(f"{'='*60}")
    
    print("\n📋 Next Steps:\n")
    
    if os_type == "Windows":
        print("1. Activate the virtual environment:")
        print(f"   {venv_path}\\Scripts\\activate")
    else:
        print("1. Activate the virtual environment:")
        print(f"   source {venv_path}/bin/activate")
    
    print("\n2. Start the API server:")
    print("   python app.py")
    
    print("\n3. In a new terminal, test the API:")
    print("   python test_api.py")
    
    print("\n4. Or use curl to test:")
    print("""   curl -X POST http://localhost:5000/summarize \\
     -H "Content-Type: application/json" \\
     -d '{
       "text": "Your long text here that needs to be summarized..."
     }'""")
    
    print(f"\n{'='*60}")
    print("📖 Documentation: See README.md for full API documentation")
    print("🚀 Happy Summarizing!")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    main()
