"""Interactive, local-only two-terminal simulation; no network or RF transport."""
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import parse_qs,urlparse
from ground.relay import Relay,Packet
import html,time
relay=Relay()
seq={"A":0,"B":0}
def esc(value): return html.escape(str(value))
def panel(node):
    other="B" if node=="A" else "A"
    now=time.monotonic()
    inbox=relay.available(node,now)
    rows=""
    for p in inbox:
        rows+=f"<li>{esc(p.source)} #{p.seq}: {esc(p.body)}<form method=post action=/ack><input type=hidden name=node value={node}><input type=hidden name=source value={p.source}><input type=hidden name=seq value={p.seq}><button>Acknowledge</button></form></li>"
    receipts=[f"{s} #{n} acknowledged by {d}" for (s,n),(d,expiry) in relay.receipts.items() if s==node]
    return f"<section><h2>Terminal {node}</h2><form method=post action=/send><input type=hidden name=node value={node}><input name=body maxlength=64 required placeholder='Message to {other}'><button>Relay</button></form><h3>Inbox</h3><ul>{rows or '<li>No pending messages</li>'}</ul><h3>Receipts</h3><p>{esc('; '.join(receipts) or 'None')}</p></section>"
def page(notice=""):
    return ("<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>CHAN-CONTROL</title><style>body{font:16px system-ui;background:#102331;color:#eef;padding:2rem;max-width:1000px;margin:auto}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:1rem}section{background:#20394b;padding:1rem;border-radius:8px}input,button{padding:.5rem;margin:.3rem}li form{display:inline}a{color:#9edaff}</style><h1>CHAN-CONTROL</h1><p>Local bench relay — no live flight data or RF.</p><p>"+esc(notice)+"</p><main>"+panel("A")+panel("B")+"</main><p><a href='/'>Refresh inboxes</a></p></html>").encode()
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlparse(self.path).path!="/": return self.send_error(404)
        self.respond(page())
    def respond(self,body):
        self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
    def do_POST(self):
        try:
            length=int(self.headers.get("Content-Length","0"))
            if not 0<length<=1024: return self.send_error(400)
            fields=parse_qs(self.rfile.read(length).decode())
            node=fields["node"][0]
            if node not in ("A","B"): return self.send_error(400)
            if self.path=="/send":
                seq[node]+=1
                status=relay.accept(Packet(node,"B" if node=="A" else "A",seq[node],fields["body"][0],time.monotonic()+60))
            elif self.path=="/ack":
                status="ACK" if relay.acknowledge(fields["source"][0],int(fields["seq"][0]),node) else "NO MATCH"
            else: return self.send_error(404)
            self.respond(page(status))
        except (KeyError,ValueError,UnicodeError): self.send_error(400)
if __name__=="__main__": HTTPServer(("127.0.0.1",8080),Handler).serve_forever()
