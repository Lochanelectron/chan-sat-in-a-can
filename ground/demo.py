from ground.relay import Relay,Packet
def run():
    r=Relay(); p=Packet("A","B",1,"Emergency exercise: all safe",60)
    accepted=r.accept(p,0); delivered=r.available("B",1)
    ack=r.acknowledge("A",1,"B",2)
    return {"mode":"BENCH_SYNTHETIC","relay_status":accepted,"received":[x.body for x in delivered],"destination_ack":ack}
if __name__=="__main__":
    import json
    print(json.dumps(run(),indent=2))
