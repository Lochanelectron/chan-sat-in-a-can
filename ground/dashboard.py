from http.server import BaseHTTPRequestHandler,HTTPServer
from ground.demo import run
import html,json
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        payload=html.escape(json.dumps(run(),indent=2))
        body=("<!doctype html><meta charset=utf-8><title>CHAN-CONTROL</title><style>body{font:18px system-ui;background:#102331;color:#eef;padding:2rem}pre{background:#20394b;padding:1rem}</style><h1>CHAN-CONTROL</h1><p>Bench simulation — no live flight data.</p><pre>"+payload+"</pre>").encode()
        self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
if __name__=="__main__": HTTPServer(("127.0.0.1",8080),Handler).serve_forever()
