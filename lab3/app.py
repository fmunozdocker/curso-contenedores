import os
from http.server import BaseHTTPRequestHandler, HTTPServer

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        ambiente = os.getenv("AMBIENTE", "no-definido")
        api_key = os.getenv("API_KEY", "no-definido")
        version = os.getenv("APP_VERSION", "3.0.0")
        body = f"""<h1>Lab 3 - Felipe Munoz</h1>
<p>AMBIENTE: {ambiente}</p>
<p>APP_VERSION: {version}</p>
<p>API_KEY configurada: {'SI' if api_key != 'no-definido' else 'NO'}</p>
<p>Ruta: {self.path}</p>"""
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body.encode())
    def log_message(self, *a): pass

HTTPServer(("0.0.0.0", 8080), H).serve_forever()
