import http.server
import socketserver
import os
import sys
import mimetypes
import webbrowser
import threading
import time
import re

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('application/javascript', '.mjs')
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('image/webp', '.webp')
mimetypes.add_type('image/svg+xml', '.svg')
mimetypes.add_type('image/jpeg', '.jpg')
mimetypes.add_type('image/png', '.png')
mimetypes.add_type('audio/mpeg', '.mp3')
mimetypes.add_type('font/woff2', '.woff2')
mimetypes.add_type('font/woff', '.woff')

class RangeRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Cache-Control', 'no-cache, must-revalidate')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def do_GET(self):
        # Clean query strings
        path_only = self.path.split('?')[0].split('#')[0]
        local_path = os.path.normpath(os.path.join(DIRECTORY, path_only.lstrip('/')))

        # SPA fallback if path doesn't exist
        if not os.path.exists(local_path) and not os.path.splitext(path_only)[1]:
            self.path = '/index.html'
            return super().do_GET()

        # Handle range requests for audio files
        range_header = self.headers.get('Range', None)
        if range_header and os.path.isfile(local_path):
            return self.send_range_response(local_path, range_header)

        return super().do_GET()

    def send_range_response(self, file_path, range_header):
        match = re.match(r'bytes=(\d+)-(\d*)', range_header)
        if not match:
            return super().do_GET()

        file_size = os.path.getsize(file_path)
        start = int(match.group(1))
        end = int(match.group(2)) if match.group(2) else file_size - 1

        if start >= file_size or end >= file_size or start > end:
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{file_size}')
            self.end_headers()
            return

        content_length = end - start + 1
        content_type, _ = mimetypes.guess_type(file_path)
        content_type = content_type or 'application/octet-stream'

        self.send_response(206)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Range', f'bytes {start}-{end}/{file_size}')
        self.send_header('Content-Length', str(content_length))
        self.end_headers()

        with open(file_path, 'rb') as f:
            f.seek(start)
            bytes_left = content_length
            while bytes_left > 0:
                chunk = f.read(min(65536, bytes_left))
                if not chunk:
                    break
                self.wfile.write(chunk)
                bytes_left -= len(chunk)

def open_browser():
    time.sleep(1)
    webbrowser.open(f'http://localhost:{PORT}')

if __name__ == '__main__':
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), RangeRequestHandler) as httpd:
        print(f"==================================================")
        print(f" The Wedding of Tom Holland & Zendaya")
        print(f" Server running at: http://localhost:{PORT}")
        print(f" Press Ctrl+C to stop.")
        print(f"==================================================")
        if '--no-open' not in sys.argv:
            threading.Thread(target=open_browser, daemon=True).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")
