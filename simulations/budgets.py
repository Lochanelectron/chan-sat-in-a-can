"""Budget checks and passive drift sensitivity, not flight prediction."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def total(file,field):
    with (ROOT/"hardware"/file).open() as f:
        return sum(int(r[field]) for r in csv.DictReader(f))
if __name__=="__main__":
    print("BOM INR",total("bom.csv","total_inr"))
    print("Mass g",total("mass.csv","allocated_g"))
    print("Gross energy Wh",7.4*2.2)
    print("Conservative hours at 3 W",7.4*2.2*.7/3)
    print("Passive descent drift sensitivity only (600 m, 4.5 m/s assumed):")
    for wind in (2,3,5,8): print(wind,round(600/4.5*wind))
