"""
Simple HTTP server for serving the frontend
"""
import http.server
import socketserver
import os
import sys

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()
    
    def log_message(self, format, *args):
        # Suppress default logging to reduce noise
        return

def run_frontend_server(port=3000):
    """Run the frontend server"""
    # Get the frontend directory - backend/api is current location
    # We need to go to frontend/public
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(current_dir))  # c:\z1
    frontend_dir = os.path.join(project_root, 'frontend', 'public')
    
    # Verify frontend directory exists
    if not os.path.exists(frontend_dir):
        print(f"[-] Error: Frontend directory not found at {frontend_dir}")
        sys.exit(1)
    
    print(f"[+] Serving frontend from: {frontend_dir}")
    
    # Change to frontend directory
    original_dir = os.getcwd()
    os.chdir(frontend_dir)
    
    # Create handler
    handler = MyHTTPRequestHandler
    
    with socketserver.TCPServer(("", port), handler) as httpd:
        print(f"[+] Frontend server running at http://localhost:{port}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[OK] Server stopped")
        finally:
            os.chdir(original_dir)

if __name__ == "__main__":
    run_frontend_server()
