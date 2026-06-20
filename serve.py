import http.server, os

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory="/Users/golf/Documents/Car Cutting", **kw)
    def log_message(self, *a): pass

http.server.HTTPServer(("", 8080), H).serve_forever()
