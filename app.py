# simple_server.py
from http.server import HTTPServer, SimpleHTTPRequestHandler

PORT = 8000

with HTTPServer(("", PORT), SimpleHTTPRequestHandler) as httpd:
    print(f"Сервер запущен на http://localhost:{PORT}")
    httpd.serve_forever()