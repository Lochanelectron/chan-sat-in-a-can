import unittest,json
from ground.serial_logger import validate
def record():
    return dict(schema=1,mode="AVIONICS_BENCH",seq=0,uptime_ms=1000,p1_pa=96000,p2_pa=96001,t1_c=25,t2_c=26,pressure_delta_pa=-1,accel_mps2=[0,0,9.8],gyro_radps=[0,0,0],mag_ut=None,gnss_fix=False,lat_deg=None,lon_deg=None,gnss_msl_m=None,fix_age_ms=None,satellites=None,hdop=None)
class SerialTest(unittest.TestCase):
    def test_good(self):self.assertEqual(validate(json.dumps(record())),record())
    def test_invalid(self):
        for patch in (dict(p1_pa=0),dict(p1_pa=float("nan")),dict(seq=True),dict(accel_mps2=[1,2]),dict(gnss_fix=True),dict(lat_deg=1)):
            self.assertIsNone(validate(json.dumps(record()|patch)))
    def test_valid_fix(self):
        r=record()|dict(gnss_fix=True,lat_deg=0,lon_deg=0,fix_age_ms=20)
        self.assertEqual(validate(json.dumps(r)),r)
        self.assertIsNone(validate(json.dumps(r|dict(fix_age_ms=4000))))
    def test_missing(self):
        r=record();del r["p2_pa"];self.assertIsNone(validate(json.dumps(r)))
