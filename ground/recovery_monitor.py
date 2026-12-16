"""Ground-only WGS84 coordinate comparison for recovery observation."""
import math
def range_bearing(lat,lon,ref_lat,ref_lon):
    vals=(lat,lon,ref_lat,ref_lon)
    if not all(math.isfinite(v) for v in vals) or abs(lat)>90 or abs(ref_lat)>90 or abs(lon)>180 or abs(ref_lon)>180:
        raise ValueError("invalid coordinates")
    a,b=map(math.radians,(lat,ref_lat))
    d=math.radians(ref_lon-lon)
    q=math.sin((b-a)/2)**2+math.cos(a)*math.cos(b)*math.sin(d/2)**2
    distance=2*6371008.8*math.asin(math.sqrt(min(1,max(0,q))))
    bearing=(math.degrees(math.atan2(math.sin(d)*math.cos(b),math.cos(a)*math.sin(b)-math.sin(a)*math.cos(b)*math.cos(d)))+360)%360
    return distance, (None if distance<0.01 else bearing)
