"""Run with python3 -B test_review.py."""
import math
import unittest
import review as r

class Screen(unittest.TestCase):
    def setUp(self):
        self.parts=r.read(r.HERE/'mass.csv')
        self.head=[p for p in self.parts if p.group=='head']
        self.groups={g:r.cog([p for p in self.parts if p.group==g]) for g in ('head','fork','fixed')}

    def test_original(self):
        m,x,y,z=r.cog(self.head)
        self.assertAlmostEqual(m,437.354,places=3)
        self.assertAlmostEqual(y,-35.019,places=3)
        self.assertAlmostEqual(z,191.334,places=3)
        self.assertAlmostEqual(r.gravity(m,y+35,z-185,8),-3.861,places=3)
        self.assertAlmostEqual(r.pitch_inertia(self.head),.0010287,places=7)
        self.assertAlmostEqual(max(r.yaw_inertia(self.parts,t) for t in (-8,0,8)),.0022493,places=7)

    def test_contacts(self):
        self.assertAlmostEqual(r.stop(12.5,3,20),13.739,places=3)
        self.assertAlmostEqual(r.stop(25,3,32),20.106,places=3)
        self.assertAlmostEqual(r.belt()['length'],160,places=5)
        self.assertAlmostEqual(r.belt()['span'],35.630,places=3)

    def test_band(self):
        m,x,y,z=r.cog(self.head)
        lo,hi=r.pitch_band(m,z-185)
        self.assertLess(lo,y+35)
        self.assertGreater(hi,y+35)
        self.assertAlmostEqual(abs(r.gravity(m,lo,z-185,8)),7,places=6)
        self.assertAlmostEqual(abs(r.gravity(m,hi,z-185,-8)),7,places=6)

    def test_tipping(self):
        m,*xyz=r.cog(self.parts)
        for a,b in zip(r.point(self.groups,0,0),xyz):self.assertAlmostEqual(a,b)
        margins=r.footprint(self.groups,-25,47,32,0,10.34)
        self.assertAlmostEqual(margins[0][2],.377,places=3)
        self.assertLess(r.footprint(self.groups,-8,47,32,0,10.34)[0][2],0)

    def test_peak(self):
        p=r.profile(12,1,.001,4,3,.75,.000001)
        self.assertAlmostEqual(math.degrees(p['v']),22.5)
        self.assertAlmostEqual(p['a'],1.209,places=3)
        self.assertGreater(r.profile(12,.48,.001,4,3,.75,.000001)['required'],p['required'])

if __name__=='__main__':unittest.main()
