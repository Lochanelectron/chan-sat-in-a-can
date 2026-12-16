"""Transport-independent authenticated prototype frames; no RF transport."""
import struct,hmac,hashlib
HEADER=struct.Struct(">2sBBBHBI") # magic,version,source,dest,sequence,length,TTL ms
TAG=16
MAX_BODY=64
def encode(source,dest,seq,ttl_ms,body,key):
    payload=body.encode("utf-8")
    if source not in (1,2) or dest not in (1,2) or source==dest or not 0<=seq<=65535 or not 0<ttl_ms<=120000 or len(payload)>MAX_BODY or len(key)<16:
        raise ValueError("invalid frame")
    data=HEADER.pack(b"CL",1,source,dest,seq,len(payload),ttl_ms)+payload
    return data+hmac.digest(key,data,"sha256")[:TAG]
def decode(raw,key):
    if len(key)<16 or len(raw)<HEADER.size+TAG: raise ValueError("invalid length/key")
    data,tag=raw[:-TAG],raw[-TAG:]
    if not hmac.compare_digest(tag,hmac.digest(key,data,"sha256")[:TAG]): raise ValueError("authentication failed")
    magic,v,source,dest,seq,length,ttl=HEADER.unpack(data[:HEADER.size])
    payload=data[HEADER.size:]
    if magic!=b"CL" or v!=1 or source not in (1,2) or dest not in (1,2) or source==dest or not 0<ttl<=120000 or length!=len(payload) or length>MAX_BODY:
        raise ValueError("invalid fields")
    return source,dest,seq,ttl,payload.decode("utf-8")
