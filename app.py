from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = b"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>My Links</title>
</head>
<body>
    <h1>My Links</h1>
    <ul>
        <li><a href="https://github.com/">GitHub</a></li>
        <li><a href="https://www.python.org/">Python</a></li>
        <li><a href="https://www.wikipedia.org/">Wikipedia</a></li>
    </ul>
</body>
</html>
"""


class LinksHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.partition("?")[0] != "/":
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()
        self.wfile.write(PAGE)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), LinksHandler) as server:
        server.serve_forever()
