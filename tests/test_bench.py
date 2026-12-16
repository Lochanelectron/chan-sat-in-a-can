import unittest
from ground.relay import Relay,Packet
from ground.recovery_monitor import range_bearing
from simulations.budgets import total
class TestBench(unittest.TestCase):
    def test_relay(self):
        r=Relay(1); p=Packet("A","B",7,"test",10)
        self.assertEqual(r.accept(p,0),"QUEUED")
        self.assertEqual(r.accept(p,1),"DUPLICATE")
        self.assertEqual(r.accept(Packet("B","A",8,"x",10),1),"FULL")
        self.assertFalse(r.acknowledge("A",7,"A",2))
        self.assertEqual(r.available("B",2),[p])
        self.assertTrue(r.acknowledge("A",7,"B",3))
        self.assertEqual(r.accept(p,4),"DUPLICATE")
        self.assertEqual(r.available("B",11),[])
    def test_expired(self):
        r=Relay();p=Packet("A","B",1,"x",1)
        self.assertEqual(r.accept(p,0),"QUEUED")
        self.assertEqual(r.available("B",2),[])
    def test_coordinates(self):
        self.assertEqual(range_bearing(0,0,0,0),(0,None))
        d,b=range_bearing(0,0,0,.001)
        self.assertAlmostEqual(d,111.195,places=2)
        self.assertAlmostEqual(b,90)
        with self.assertRaises(ValueError): range_bearing(91,0,0,0)
    def test_budgets(self):
        self.assertEqual(total("bom.csv","total_inr"),24300)
        self.assertEqual(total("mass.csv","allocated_g"),1000)
if __name__=="__main__": unittest.main()
