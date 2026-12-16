import unittest
from ground.wire import encode,decode
class WireTest(unittest.TestCase):
    def test_roundtrip(self):
        key=b"synthetic-test-key-not-for-flight"
        raw=encode(1,2,17,60000,"hello",key)
        self.assertEqual(decode(raw,key),(1,2,17,60000,"hello"))
    def test_tamper(self):
        key=b"synthetic-test-key-not-for-flight"
        raw=bytearray(encode(1,2,17,60000,"hello",key));raw[-1]^=1
        with self.assertRaises(ValueError): decode(raw,key)
    def test_limits(self):
        key=b"synthetic-test-key-not-for-flight"
        with self.assertRaises(ValueError): encode(1,2,17,60000,"x"*65,key)
        with self.assertRaises(ValueError): encode(1,1,17,60000,"x",key)
