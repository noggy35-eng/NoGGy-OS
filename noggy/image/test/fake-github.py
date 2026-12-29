# A pretend GitHub for boot-test.sh, which drops the connection once and can send a damaged file.
import hashlib, json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
data = os.urandom(9 << 20)
open('/tmp/new-system', 'wb').write(data)


class Page(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith('/releases'):
            def release(version, test, files=('knulli.update',)):
                return {'tag_name': 'noggy-os-' + version, 'draft': False, 'prerelease': test, 'assets': [
                    {'name': n, 'state': 'uploaded', 'size': len(data), 'digest': 'sha256:' + hashlib.sha256(data).hexdigest(),
                     'browser_download_url': 'http://127.0.0.1:8099/file'} for n in files]}
            body = json.dumps([release('99.0', True), release('99.1', True), release('100.0', True, ()), release(sys.argv[1], False),
                               {'tag_name': 'something-else', 'draft': False, 'prerelease': False, 'assets': []}]).encode()
            self.send_response(200)
            self.send_header('Content-Length', len(body))
            self.end_headers()
            return self.wfile.write(body)
        open('/tmp/downloads', 'a').write(self.path + '\n')
        start = int(self.headers.get('Range', 'bytes=0-')[6:].split('-')[0])
        body = data[start:] if os.path.exists('/tmp/good') else bytes(len(data) - start)
        self.send_response(206)
        self.send_header('Content-Length', len(body))
        self.end_headers()
        if os.path.exists('/tmp/good') and not os.path.exists('/tmp/dropped'):
            open('/tmp/dropped', 'w').close()
            self.wfile.write(body[:4 << 20])
            return self.connection.close()
        self.wfile.write(body)


HTTPServer(('127.0.0.1', 8099), Page).serve_forever()
