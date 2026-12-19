"""Local synthetic replay UI; no hardware, network telemetry or control."""
from http.server import BaseHTTPRequestHandler,HTTPServer
import json
from analysis import replay
DATA=json.dumps(list(replay()))
PAGE="""<!doctype html><meta charset=utf-8><title>CHAN-NAV | Internal review</title><style>body{font:18px system-ui;background:#102331;color:#e6eff5;max-width:900px;margin:3rem auto;padding:1rem}section{padding:1rem;background:#20394b}canvas{width:100%;background:#fff}button{padding:.6rem}strong{color:#f7c56e}</style><h1>CHAN-NAV | Recovery dashboard</h1><strong>SYNTHETIC REPLAY ONLY — not live telemetry</strong><section><p id=state></p><p id=values></p><p>GNSS: not connected • Recovery coordinates: not configured</p><button onclick='i=0;draw()'>Restart</button><button onclick='playing=!playing'>Pause / resume</button></section><canvas id=plot width=800 height=300></canvas><script>const data=__DATA__;let i=0,playing=true;const c=document.getElementById('plot').getContext('2d');function draw(){let [t,h,v,s]=data[i];state.textContent=s;values.textContent='Simulated time '+t+' s | Altitude '+h+' m AGL | Descent '+v+' m/s';c.clearRect(0,0,800,300);c.strokeStyle='#999';c.beginPath();c.moveTo(35,120);c.lineTo(790,120);c.stroke();c.fillStyle='#222';c.fillText('600 m reference',40,115);c.strokeStyle='#176d8e';c.lineWidth=3;c.beginPath();for(let j=0;j<=i;j++){let x=35+data[j][0]/320*750,y=280-data[j][1]/1000*266.67;j?c.lineTo(x,y):c.moveTo(x,y)}c.stroke()}draw();setInterval(()=>{if(playing&&i<data.length-1){i++;draw()}},150)</script>"""
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!="/":return self.send_error(404)
  b=PAGE.replace("__DATA__",DATA).encode()
  self.send_response(200);self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
if __name__=="__main__":HTTPServer(("127.0.0.1",8081),H).serve_forever()
