#!/usr/bin/env python3
import http.server
import socketserver
import os
import sys

PORT = 8089
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Prevent aggressive browser caching during active research updates
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

    def log_message(self, format, *args):
        # Clean logging
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), format % args))

def run_server(port=PORT):
    os.chdir(DIRECTORY)
    # Enable address reuse
    socketserver.TCPServer.allow_reuse_address = True
    try:
        with socketserver.TCPServer(("0.0.0.0", port), CustomHandler) as httpd:
            print(f"==================================================")
            print(f"🌌 Portal Riset Mandiri Materi Gelap Aktif!")
            print(f"🌐 Akses Lokal HP / Termux : http://localhost:{port}")
            print(f"🌐 Akses IP Lokal          : http://127.0.0.1:{port}")
            print(f"📁 Direktori Dokumen       : {DIRECTORY}")
            print(f"==================================================")
            sys.stdout.flush()
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98: # Address already in use
            print(f"Port {port} sedang digunakan. Mencoba port {port + 1}...")
            run_server(port + 1)
        else:
            raise e

if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    run_server(p)
