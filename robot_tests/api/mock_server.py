import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from robot.api.deco import keyword, library


@library(scope="SUITE")
class MockServer:
    def __init__(self):
        self._server = None
        self._thread = None
        self._posts = {}
        self._next_post_id = 1

    @keyword("Start Mock Server")
    def start_mock_server(self, port):
        if self._server is not None:
            raise RuntimeError("Mock server is already running")

        self._posts = {}
        self._next_post_id = 1
        handler = self._make_handler()
        self._server = ThreadingHTTPServer(("127.0.0.1", int(port)), handler)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
        self._thread.start()

    @keyword("Stop Mock Server")
    def stop_mock_server(self):
        if self._server is None:
            return

        server = self._server
        thread = self._thread
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

        self._server = None
        self._thread = None
        if thread.is_alive():
            raise RuntimeError("Mock server did not stop within 5 seconds")

    def _make_handler(self):
        posts = self._posts
        library = self

        class RequestHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                path = urlparse(self.path).path
                if path == "/users/1":
                    self._send_json(
                        200,
                        {
                            "id": 1,
                            "name": "Bret",
                            "username": "Bret",
                            "email": "bret@example.com",
                        },
                    )
                    return

                if path.startswith("/posts/"):
                    post_id = path.rsplit("/", 1)[-1]
                    post = posts.get(post_id)
                    if post is not None:
                        self._send_json(200, post)
                        return

                self._send_json(404, {"error": "Not found"})

            def do_POST(self):
                if urlparse(self.path).path != "/posts":
                    self._send_json(404, {"error": "Not found"})
                    return

                try:
                    content_length = int(self.headers.get("Content-Length", "0"))
                    payload = json.loads(self.rfile.read(content_length))
                except (ValueError, json.JSONDecodeError):
                    self._send_json(400, {"error": "Invalid JSON"})
                    return

                if not isinstance(payload, dict):
                    self._send_json(400, {"error": "Expected a JSON object"})
                    return

                post_id = str(library._next_post_id)
                library._next_post_id += 1
                post = {**payload, "id": int(post_id)}
                posts[post_id] = post
                self._send_json(201, post)

            def _send_json(self, status, body):
                response = json.dumps(body).encode("utf-8")
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(response)))
                self.end_headers()
                self.wfile.write(response)

            def log_message(self, format, *args):
                return

        return RequestHandler
