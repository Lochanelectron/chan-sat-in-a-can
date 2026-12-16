"""In-process bench relay: bounded queues and destination receipts, no RF."""
from dataclasses import dataclass
from collections import OrderedDict
import time
@dataclass(frozen=True)
class Packet:
    source: str
    dest: str
    seq: int
    body: str
    expiry: float
class Relay:
    def __init__(self, capacity=32):
        if capacity < 1: raise ValueError("capacity")
        self.capacity=capacity
        self.pending=OrderedDict()
        self.receipts=OrderedDict()
    def purge(self, now):
        for k,p in list(self.pending.items()):
            if p.expiry <= now: del self.pending[k]
        for k,(_,expiry) in list(self.receipts.items()):
            if expiry <= now: del self.receipts[k]
    def accept(self,p,now=None):
        now=time.monotonic() if now is None else now
        self.purge(now)
        k=(p.source,p.seq)
        if p.source not in ("A","B") or p.dest not in ("A","B") or p.source==p.dest or p.expiry<=now or len(p.body.encode())>64:
            return "INVALID"
        if k in self.pending or k in self.receipts: return "DUPLICATE"
        if len(self.pending)>=self.capacity: return "FULL"
        self.pending[k]=p
        return "QUEUED"
    def available(self,dest,now=None):
        self.purge(time.monotonic() if now is None else now)
        return [p for p in self.pending.values() if p.dest==dest]
    def acknowledge(self,source,seq,dest,now=None):
        now=time.monotonic() if now is None else now
        self.purge(now)
        k=(source,seq); p=self.pending.get(k)
        if p is None or p.dest!=dest: return False
        self.receipts[k]=(dest,p.expiry)
        while len(self.receipts)>self.capacity: self.receipts.popitem(last=False)
        del self.pending[k]
        return True
