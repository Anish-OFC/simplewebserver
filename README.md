# EX01 - Developing a Simple Webserver

## AIM
To develop a simple webserver to serve HTML pages and display the list of protocols in the TCP/IP Protocol Suite.

## STUDENT DETAILS
- Name: Anish
- Register Number: 26019032

## REQUIREMENTS
- Python 3
- A web browser

## FILES
- `server.py` - Python program that starts the HTTP server and handles browser requests.
- `index.html` - Web page displaying common TCP/IP protocols and student details.

## HOW TO RUN
1. Download or clone this repository.
2. Open a terminal in this folder.
3. Run the command:

   ```bash
   python server.py
   ```

4. Open a browser and visit http://127.0.0.1:8000
5. Press Ctrl+C in the terminal to stop the server.

## PROGRAM - server.py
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
    print("\nServer stopped.")
    server.server_close()
```

## OUTPUT
The browser displays the TCP/IP Protocol Suite webpage with student details and descriptions of HTTP, HTTPS, FTP, SMTP, DNS, TCP, UDP, IP, DHCP and SSH.

## RESULT
The simple webserver was implemented using Python and successfully serves the HTML page on localhost port 8000.
