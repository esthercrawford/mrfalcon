"""Passive-pitch design study. No I/O to hardware. Positive angles lower the nose.
Use mm, g, N, seconds, mN m and mJ. Angles within equations are radians."""
from pathlib import Path
from math import cos,sin,sqrt,pi,radians as rad,degrees as deg
import csv,sys,itertools
from dataclasses import dataclass,replace

def load(f):
    with open(f) as stream:
        rows=[(float(i['Estimated g']),float(i['Y mm'])+35,float(i['Z mm'])-185) for i in csv.DictReader(stream)]
    mass=sum(t[0] for t in rows)
    return (mass,*(sum(t[0]*t[j] for t in rows)/mass for j in [1,2]))
@dataclass
class Model:
    mass:float
    y:float
    z:float
    tension:float=1.22  # force at nominal 57 mm between 4 mm pins
    rate:float=.10
    bias:float=0.        # extra signed output torque in mN m
    radius:float=32
    drop:float=89
    J:float=.0011       # estimated moving + reflected mass, kg m²
    def length(self,a):
        return sqrt((self.drop-self.radius)**2+2*self.radius*self.drop*(1-cos(a)))
    def force(self,a):
        return max(0,self.tension+self.rate*(self.length(a)-57))
    def torque(self,a):
        return self.bias+.00980665*self.mass*(self.z*sin(a)-self.y*cos(a))-self.force(a)*self.radius*self.drop*sin(a)/self.length(a)
    def U(self,a):
        delta=self.length(a)-57
        return (.00980665*self.mass*(self.y*sin(a)+self.z*(cos(a)-1))
                +self.tension*delta+.5*self.rate*delta**2-self.bias*a)
    def K(self,speed):
        return 500*self.J*speed**2
    def minimum(self):
        lo,hi=map(rad,(-13.74,13.74))
        for _ in range(48):
            mid=(lo+hi)/2
            if self.torque(mid)>0: lo=mid
            else: hi=mid
        return (lo+hi)/2
    def arc(self,energy):
        mid=self.minimum()
        def end(limit):
            lo,hi=mid,rad(limit)
            if energy>=self.U(hi):return limit
            for _ in range(40):
                q=.5*(lo+hi)
                if self.U(q)<energy:lo=q
                else:hi=q
            return deg(hi)
        return end(-13.74),end(13.74)
    def bound(self):
        # Conservative combination of biggest endpoint energy AND max speed.
        # Holds while net torque decreases with angle and the spring is taut.
        assert self.force(0)>0
        assert all(self.torque(rad(k/10))>self.torque(rad((k+1)/10)) for k in range(-138,138))
        E=max(self.U(rad(i)) for i in [-8,8])+self.K(rad(22.5))
        return max(map(abs,self.arc(E)))
    def peak(self):
        return max(abs(self.torque(rad(i))) for i in [-8,8])
def poke(t):
    for a,b,d in [(0,8,1),(8,-4,1),(-4,-4,.105),(-4,6,1),(6,-3,1),(-3,-3,.155),(-3,0,1)]:
        if t<=d:
            u=t/d
            return rad(a+(b-a)*u**3*(10-15*u+6*u*u)),rad((b-a)*30*u*u*(1-u)**2/d)
        t-=d
    return 0,0
def audit(m):
    print(f'Head {m.mass:.2f} g, y {m.y:+.3f}, z {m.z:+.3f} mm')
    print('Neutral force, small-angle net stiffness, equilibrium deg',m.force(0),-m.torque(.001)*500+m.torque(-.001)*500,deg(m.minimum()))
    for i in [0,8,13.74]:
        print(i, 'deg, mm, N, mN m at + and -',*[round(t,4) for t in [m.length(rad(i)),m.force(rad(i)),m.torque(rad(i)),m.torque(-rad(i))]])
    cuts=[]
    for i in range(5261):
        q,v=poke(i/1000)
        cuts.append((m.U(q)+m.K(v),i))
    e,time=max(cuts)
    print('Worst double poke release time ms and arc deg',time,m.arc(e))
    print('All commanded poses bound incl peak speed',m.bound())
    cases=[]
    for force,stiff,bias,z,J in itertools.product([1.18,1.26],[.07,.13],[-.6,.6],[m.z-.5,m.z+.5],[.0009,.0013]):
        x=replace(m,tension=force,rate=stiff,bias=bias,z=z,J=J)
        cases.append((x.bound(),x.peak(),abs(deg(x.minimum())),force,stiff,bias,z,J))
    print('32 corner cases. Worst bound deg, peak net mN m, absolute equilibrium deg',*[max(t[i] for t in cases) for i in range(3)])
    print('Peak required motor mN m with 2x screen',2*((max(t[1] for t in cases)+3+1.3*1.21)/(3*.75)+.00363))
    for b in [0,.6,1,1.5,2,3]:
        print('Bias ±',b, 'mN m, bound deg',max(replace(m,bias=s*b).bound() for s in [-1,1]))
    return cases
if __name__=='__main__':
    setup=Model(*load(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Head.csv')))
    rows=audit(setup)
    if len(sys.argv)>2:
        with open(sys.argv[2],'w',newline='') as out:
            w=csv.writer(out);w.writerow(['Max magnitude deg clipped at stop','Peak command net mN m','Rest offset deg','F57 N','Rate N/mm','Added bias mN m','Relative Z mm','J kg m2'])
            w.writerows([[round(x,7) for x in row] for row in rows])
