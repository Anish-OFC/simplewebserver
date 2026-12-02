# EX.No: 01 DEVELOP A SIMPLE WEBSERVER

## Date
02-12-2026

## AIM

To develop a simple webserver to serve HTML pages and display the list of protocols in the TCP/IP Protocol Suite.

## ALGORITHM

1. Import the `HTTPServer` and `SimpleHTTPRequestHandler` classes from Python's `http.server` module.
2. Set the host address to `127.0.0.1` and port number to `8000`.
3. Create a custom request handler class.
4. Handle browser GET requests and display the requested path in the terminal.
5. Add a custom response header for the student project.
6. Create an HTTP server using the host, port and custom request handler.
7. Start the server using `serve_forever()`.
8. Open the local server address in a browser to view the HTML page.
9. Stop the server using Ctrl+C.

## PROGRAM

The program is written in Python using the built-in `http.server` module.

**Source files:**
- [Python webserver program](./server.py)
- [HTML page showing TCP/IP protocols](./index.html)

**Program - server.py**

```python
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
    print("\\nServer stopped.")
    server.server_close()
```

**How to run**

```bash
python server.py
```

Open http://127.0.0.1:8000/ in a browser.

## OUTPUT

The browser displays the TCP/IP Protocol Suite webpage with student details and descriptions of HTTP, HTTPS, FTP, SMTP, DNS, TCP, UDP, IP, DHCP and SSH.

## RESULT

The simple webserver was implemented using Python and successfully serves the HTML page on localhost port 8000.
