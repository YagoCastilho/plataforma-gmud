from http.server import BaseHTTPRequestHandler, HTTPServer
from app.main import handler

class Demo(BaseHTTPRequestHandler):
    def process(self):
        length = int(self.headers.get("Content-Length", 0))
        result = handler({
            "rawPath": self.path.split("?")[0],
            "requestContext": {"http": {"method": self.command}},
            "demo": self.headers.get("X-Demo", "Solicitante"),
            "body": self.rfile.read(length).decode() if length else None,
        })
        self.send_response(result["statusCode"])
        for key, value in result["headers"].items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(result["body"].encode())

    do_GET = do_POST = process

if __name__ == "__main__":
    print("Piloto local em http://127.0.0.1:8000", flush=True)
    HTTPServer(("127.0.0.1", 8000), Demo).serve_forever()
