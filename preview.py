"""Serve the compiled site on loopback with Pages-style clean URLs."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

DIST = Path(__file__).resolve().parent / 'dist'


class Preview(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIST), **kwargs)

    def send_head(self):
        path = urlsplit(self.path).path
        if path != '/' and '.' not in path:
            candidate = Path(self.translate_path(path + '.html'))
            if candidate.is_file():
                self.path = path + '.html'
        if not Path(self.translate_path(self.path)).exists():
            error = DIST / '404.html'
            body = error.read_bytes().replace(b'<head>', b'<head><base href="/">', 1)
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            if self.command != 'HEAD':
                self.wfile.write(body)
            return None
        return super().send_head()


if __name__ == '__main__':
    if not (DIST / 'index.html').exists():
        raise SystemExit('Run python build.py first.')
    with ThreadingHTTPServer(('127.0.0.1', 8000), Preview) as server:
        print('Open http://localhost:8000/')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
