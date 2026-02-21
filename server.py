import http.server
import os

os.chdir("/Users/franfernandez/Desktop/carpeta sin título")
handler = http.server.SimpleHTTPRequestHandler
with http.server.HTTPServer(("", 8080), handler) as httpd:
    print("Servidor en http://localhost:8080")
    httpd.serve_forever()
