"""Illustrative constant-speed vertical descent / sensitivity, not flight control."""
from math import sqrt
import csv
from pathlib import Path
def duration(height,speed):
    if height<0 or speed<=0: raise ValueError("positive speed and nonnegative height required")
    return height/speed
def density_ratio(rho_ref,rho):
    if min(rho_ref,rho)<=0: raise ValueError("positive density required")
    return sqrt(rho_ref/rho)
def replay():
    # Synthetic visualization; no real event timing or deployment commands.
    for t in range(0,321,2):
        if t<20: yield t,1000-20*t,20,"PRIMARY (synthetic)"
        elif t<320: yield t,600-2*(t-20),2,"SECONDARY (synthetic)"
        else: yield t,0,0,"LANDED (synthetic)"
if __name__=="__main__":
    for v in (1,2,3): print(f"600 m at {v} m/s: {duration(600,v):.0f} s (ideal)")
    for rho in (1.0,1.1,1.2): print(f"Density {rho}: relative speed {density_ratio(1.1,rho):.3f}")
    with (Path(__file__).parent/"mass.csv").open() as f: mass=sum(int(r["allocation_g"]) for r in csv.DictReader(f))
    print(f"Unmeasured recovery allocation: {mass} g; margin {300-mass} g")
