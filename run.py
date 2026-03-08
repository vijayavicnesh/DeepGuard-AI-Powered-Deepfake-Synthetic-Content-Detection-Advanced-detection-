#!/usr/bin/env python3
"""
Run the Deepfake Detection Application
Starts both backend API and frontend server
"""
import subprocess
import time
import os
import sys
import platform
import signal

def run_application():
    """Start backend and frontend servers"""
    
    # Get the current directory (c:\z1)
    project_root = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(project_root, 'backend')
    
    print("=" * 60)
    print("[*] Zero-Shot Deepfake Detection Application")
    print("=" * 60)
    print(f"\nProject root: {project_root}")
    print(f"Backend dir: {backend_dir}")
    print("\nStarting services...\n")
    
    # Determine the correct Python executable
    if platform.system() == 'Windows':
        venv_python = os.path.join(project_root, 'venv', 'Scripts', 'python.exe')
    else:
        venv_python = os.path.join(project_root, 'venv', 'bin', 'python')
    
    # Verify venv exists
    if not os.path.exists(venv_python):
        print(f"[-] Error: Virtual environment not found at {venv_python}")
        print("Please ensure venv has been created.")
        sys.exit(1)
    
    print(f"[+] Using Python from: {venv_python}")
    
    try:
        # Start backend API using Flask instead of Uvicorn (Windows compatibility)
        print("\n[API] Starting Backend API on http://localhost:8000...")
        backend_process = subprocess.Popen(
            [venv_python, 'api/flask_app.py'],
            cwd=backend_dir,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
        )
        
        # Give backend time to start
        time.sleep(4)
        
        # Start frontend server
        print("[UI] Starting Frontend Server on http://localhost:3000...")
        frontend_process = subprocess.Popen(
            [venv_python, 'api/frontend_server.py'],
            cwd=backend_dir,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
        )
        
        time.sleep(2)
        
        print("\n" + "=" * 60)
        print("[OK] Application is running!")
        print("=" * 60)
        print("\n[>] Open your browser and go to: http://localhost:3000")
        print("\n[>] API Documentation: http://localhost:8000/docs")
        print("\nSupported Media Types:")
        print("  - Images: JPG, PNG, BMP")
        print("  - Videos: MP4, AVI, MOV, MKV")
        print("  - Audio: MP3, WAV, FLAC, OGG")
        print("  - Text: Plain text input")
        print("\nPress Ctrl+C to stop all services\n")
        
        # Keep processes running
        try:
            while True:
                time.sleep(1)
                if backend_process.poll() is not None:
                    print("[!] Backend process stopped!")
                    break
                if frontend_process.poll() is not None:
                    print("[!] Frontend process stopped!")
                    break
        except KeyboardInterrupt:
            print("\n\nShutting down services...")
            try:
                # Use proper process group termination on Windows
                os.killpg(os.getpgid(backend_process.pid), signal.SIGTERM)
                os.killpg(os.getpgid(frontend_process.pid), signal.SIGTERM)
            except:
                # Fallback to direct termination
                backend_process.terminate()
                frontend_process.terminate()
            
            try:
                backend_process.wait(timeout=5)
                frontend_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                backend_process.kill()
                frontend_process.kill()
            
            print("[OK] All services stopped")
            sys.exit(0)
            
    except Exception as e:
        print(f"\n[-] Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_application()
