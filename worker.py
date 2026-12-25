import os
from http.server import BaseHTTPRequestHandler, HTTPServer

start = int(os.environ["START"])
end = int(os.environ["END"])

class Worker(BaseHTTPRequestHandler):
    def do_GET(self):
        result = sum(range(start, end+1))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(str(result).encode())
        
HTTPServer(("0.0.0.0",8000),Worker).serve_forever()