#!/usr/bin/env python3
"""
Dota 2 MMR Predictor - Startup Script
This script helps you start both the backend and frontend servers.
"""

import os
import sys
import subprocess
import time
import threading
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    print("🔍 Checking dependencies...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        return False
    
    # Check if Node.js is installed
    try:
        subprocess.run(["node", "--version"], check=True, capture_output=True)
        print("✅ Node.js found")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Node.js is not installed. Please install Node.js 16 or higher.")
        return False
    
    # Check if npm is installed
    try:
        subprocess.run(["npm", "--version"], check=True, capture_output=True)
        print("✅ npm found")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ npm is not installed.")
        return False
    
    return True

def setup_backend():
    """Setup and start the backend server."""
    print("\n🐍 Setting up backend...")
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("❌ Backend directory not found")
        return False
    
    # Check if virtual environment exists
    venv_dir = backend_dir / "venv"
    if not venv_dir.exists():
        print("📦 Creating virtual environment...")
        try:
            subprocess.run([sys.executable, "-m", "venv", "venv"], 
                         cwd=backend_dir, check=True)
        except subprocess.CalledProcessError:
            print("❌ Failed to create virtual environment")
            return False
    
    # Install requirements
    print("📦 Installing Python dependencies...")
    try:
        if os.name == 'nt':  # Windows
            pip_cmd = str(venv_dir / "Scripts" / "pip")
        else:  # Unix/Linux/macOS
            pip_cmd = str(venv_dir / "bin" / "pip")
        
        subprocess.run([pip_cmd, "install", "-r", "../requirements.txt"], 
                      cwd=backend_dir, check=True)
    except subprocess.CalledProcessError:
        print("❌ Failed to install Python dependencies")
        return False
    
    # Check if .env file exists
    env_file = backend_dir / ".env"
    if not env_file.exists():
        print("⚠️  .env file not found. Please create one with your API keys.")
        print("   Copy env.example to backend/.env and add your API keys.")
        return False
    
    print("✅ Backend setup complete")
    return True

def setup_frontend():
    """Setup the frontend."""
    print("\n⚛️  Setting up frontend...")
    
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("❌ Frontend directory not found")
        return False
    
    # Check if node_modules exists
    node_modules = frontend_dir / "node_modules"
    if not node_modules.exists():
        print("📦 Installing npm dependencies...")
        try:
            subprocess.run(["npm", "install"], cwd=frontend_dir, check=True)
        except subprocess.CalledProcessError:
            print("❌ Failed to install npm dependencies")
            return False
    
    print("✅ Frontend setup complete")
    return True

def start_backend():
    """Start the backend server."""
    backend_dir = Path("backend")
    
    if os.name == 'nt':  # Windows
        python_cmd = str(backend_dir / "venv" / "Scripts" / "python")
    else:  # Unix/Linux/macOS
        python_cmd = str(backend_dir / "venv" / "bin" / "python")
    
    try:
        subprocess.run([python_cmd, "app.py"], cwd=backend_dir)
    except KeyboardInterrupt:
        print("\n🛑 Backend server stopped")

def start_frontend():
    """Start the frontend development server."""
    frontend_dir = Path("frontend")
    
    try:
        subprocess.run(["npm", "start"], cwd=frontend_dir)
    except KeyboardInterrupt:
        print("\n🛑 Frontend server stopped")

def main():
    """Main function to setup and start the application."""
    print("🎮 Dota 2 MMR Predictor - Startup Script")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Setup backend
    if not setup_backend():
        print("\n❌ Backend setup failed. Please check the errors above.")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("\n❌ Frontend setup failed. Please check the errors above.")
        sys.exit(1)
    
    print("\n✅ Setup complete!")
    print("\n🚀 Starting servers...")
    print("   Backend: http://localhost:5000")
    print("   Frontend: http://localhost:3000")
    print("\nPress Ctrl+C to stop both servers")
    
    # Start both servers in separate threads
    backend_thread = threading.Thread(target=start_backend)
    frontend_thread = threading.Thread(target=start_frontend)
    
    backend_thread.daemon = True
    frontend_thread.daemon = True
    
    backend_thread.start()
    time.sleep(2)  # Give backend time to start
    frontend_thread.start()
    
    try:
        # Keep main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down servers...")
        sys.exit(0)

if __name__ == "__main__":
    main()
