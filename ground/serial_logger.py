"""Record read-only USB avionics diagnostics to local NDJSON."""
import argparse, datetime, json, math, sys
def validate(raw):
    try:
        obj=json.loads(raw,parse_constant=lambda value: (_ for _ in ()).throw(ValueError(value)))
        if not isinstance(obj,dict) or obj.get("schema")!=1 or obj.get("mode")!="AVIONICS_BENCH": return None
        for k in ("seq","uptime_ms"):
            if type(obj.get(k)) is not int or not 0<=obj[k]<=0xffffffff:return None
        for k in ("p1_pa","p2_pa","t1_c","t2_c","pressure_delta_pa","lat_deg","lon_deg","gnss_msl_m","hdop"):
            if k not in obj:return None
            v=obj[k]
            if v is not None and (type(v) not in (int,float) or not math.isfinite(v)):return None
        for k in ("accel_mps2","gyro_radps","mag_ut"):
            if k not in obj:return None
            v=obj[k]
            if v is not None and (not isinstance(v,list) or len(v)!=3 or not all(type(x) in (int,float) and math.isfinite(x) for x in v)):return None
        if type(obj.get("gnss_fix")) is not bool:return None
        lat,lon=obj["lat_deg"],obj["lon_deg"]
        if obj["gnss_fix"]:
            if lat is None or lon is None or not -90<=lat<=90 or not -180<=lon<=180:return None
            if type(obj.get("fix_age_ms")) is not int or not 0<=obj["fix_age_ms"]<=3000:return None
        elif lat is not None or lon is not None or obj.get("fix_age_ms") is not None or obj["gnss_msl_m"] is not None:return None
        for k in ("p1_pa","p2_pa"):
            if obj[k] is not None and not 30000<=obj[k]<=110000:return None
        return obj
    except (ValueError,TypeError,OverflowError,UnicodeError):return None
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("port");p.add_argument("output");p.add_argument("--baud",type=int,default=115200)
    a=p.parse_args()
    import serial
    with serial.Serial(a.port,a.baud,timeout=1) as stream,open(a.output,"x",encoding="utf-8") as log:
        print("Recording local bench data; Ctrl+C to stop.",file=sys.stderr)
        rejected=0
        try:
            while True:
                raw=stream.read_until(b"\n",4096)
                if not raw:continue
                if not raw.endswith(b"\n"):rejected+=1;continue
                obj=validate(raw)
                if obj is None:rejected+=1;continue
                obj["host_utc"]=datetime.datetime.now(datetime.timezone.utc).isoformat()
                log.write(json.dumps(obj,allow_nan=False)+"\n");log.flush()
                print(f'seq={obj["seq"]} p1={obj["p1_pa"]} p2={obj["p2_pa"]} fix={obj["gnss_fix"]}')
        except KeyboardInterrupt:print(f"Stopped; rejected lines={rejected}",file=sys.stderr)
if __name__=="__main__":main()
