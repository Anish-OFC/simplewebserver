from http.server import HTTPServer, SimpleHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8000


class CustomRequestHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        print(f"Request received: {self.path}")
        super().do_GET()

    def end_headers(self):
        self.send_header("X-Student-Project", "Simple-Webserver")
        super().end_headers()


server = HTTPServer((HOST, PORT), CustomRequestHandler)

print("Simple Webserver is running!")
print(f"Open http://{HOST}:{PORT} in your browser.")
print("Press Ctrl + C to stop the server.")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    server.server_close()
