# Created and owned by Shoukhin.
import unittest
from tool import replay
def e(*pairs):
    return [dict(at_ms=t,bytes=b) for t,b in pairs]
class Tests(unittest.TestCase):
    def test_burst(self):
        r=replay(100,100,e((0,80),(0,30),(0,20)))
        self.assertEqual([x["admitted"] for x in r["events"]],[True,False,True])
        self.assertEqual(r["admitted_bytes"],100)
        self.assertEqual(r["denied_bytes"],30)
    def test_refill(self):
        r=replay(100,100,e((0,100),(100,10),(200,10)))
        self.assertEqual(r["admitted_events"],3)
        self.assertEqual(r["final_tokens_millibytes"],0)
    def test_fractional_refill(self):
        r=replay(3,2,e((0,2),(333,1),(334,1)))
        self.assertEqual([x["admitted"] for x in r["events"]],[True,False,True])
        self.assertEqual(r["final_tokens_millibytes"],2)
    def test_capacity(self):
        r=replay(100,10,e((0,10),(1000000,11),(1000000,10)))
        self.assertEqual(r["admitted_events"],2)
        self.assertEqual(r["denied_events"],1)
    def test_empty(self):
        self.assertEqual(replay(1,5,[])["final_tokens_millibytes"],5000)
    def test_large_exact(self):
        r=replay(10**15,10**15,e((0,10**15),(1000,10**15)))
        self.assertEqual(r["admitted_bytes"],2*10**15)
    def test_invalid(self):
        for args in [(0,1,[]),(1,0,[]),(True,1,[]),(1,1,None),(1,1,e((1,1),(0,1))),(1,1,e((0,0))),(1,1,e((0,True)))]:
            with self.assertRaises(ValueError): replay(*args)
