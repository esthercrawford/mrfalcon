"""Mr Falcon I. Recompute engineering screens only. No hardware I/O or motion commands.
Use Python 3.9+. Each mass row uses g and mm in the neutral CAD frame.
"""
import argparse
import csv
from pathlib import Path
from dataclasses import dataclass
from math import asin, cos, degrees, hypot, pi, radians, sin, sqrt, isfinite
G = 9.80665
RATIO = 3
RESERVE = 2

HERE = Path(__file__).parent

@dataclass
class Part:
    name: str
    group: str
    m: float
    x: float
    y: float
    z: float
    Jxx: float
    Jyy: float
    Jzz: float
    Jyz: float

def read(path):
    rows = []
    with open(path, encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            values=[float(r[k]) for k in ['g','x','y','z','Jxx_mm2','Jyy_mm2','Jzz_mm2','Jyz_mm2']]
            if (r['group'] not in ('fixed','fork','head') or any(not isfinite(n) for n in values)
                    or min(values[0],*values[4:7])<0 or values[7]**2>values[5]*values[6]+1e-6):
                raise ValueError('Invalid part data for '+r['part'])
            rows.append(Part(r['part'],r['group'],*values))
    for g in ('fixed','fork','head'):
        if not sum(p.m for p in rows if p.group==g): raise ValueError('Missing mass in '+g)
    return rows

def overlay(parts,path):
    """Replace masses from checks/Head.csv or a two-column Part,Estimated g file."""
    head={p.name:p for p in parts if p.group=='head'}
    seen=set()
    with open(path,encoding='utf-8-sig') as file:
        for row in csv.DictReader(file):
            k=row['Part']
            m=float(row['Estimated g'])
            if not isfinite(m) or m<0 or k in seen:raise ValueError('Invalid or duplicate mass for '+k)
            seen.add(k)
            if k not in head:
                if m==0:continue
                raise ValueError('Unknown moving part '+k)
            v=head[k]
            v.m=m
            for axis in 'XYZ':
                val=row.get(axis+' mm','')
                if val.strip():
                    n=float(val)
                    if not isfinite(n):raise ValueError('Invalid coordinate')
                    setattr(v,axis.lower(),n)
    if not seen or sum(v.m for v in head.values())<=0:raise ValueError('Empty overlay')

def cog(parts):
    m=sum(p.m for p in parts)
    return [m]+[sum(getattr(p,k)*p.m for p in parts)/m for k in 'xyz']

def pitch_inertia(head):
    return 1e-9*sum(p.m*((p.y+35)**2+(p.z-185)**2+p.Jxx) for p in head)

def yaw_inertia(rows,pitch):
    c,s=cos(radians(pitch)),sin(radians(pitch))
    total=0
    for p in rows:
        if p.group=='head':
            y=-35+(p.y+35)*c-(p.z-185)*s
            j=s*s*p.Jyy+c*c*p.Jzz+2*c*s*p.Jyz
        elif p.group=='fork':y,j=p.y,p.Jzz
        else:continue
        total+=p.m*(p.x*p.x+y*y+j)
    return total*1e-9

def gravity(m,y,z,angle):
    return m*G*1e-3*(y*cos(radians(angle))-z*sin(radians(angle))) # mN m

def sample(lo,hi,step=0.1):
    n=max(1,round((hi-lo)/step))
    return [lo+(hi-lo)*i/n for i in range(n+1)]

def pitch_band(m,z,a=8,limit=7):
    # allowable CoG offset y in mm for fixed z
    bounds=[]
    for p in sample(-a,a):
        c,s=cos(radians(p)),sin(radians(p))
        bounds.append(((z*s-limit*1e3/(m*G))/c,(z*s+limit*1e3/(m*G))/c))
    return max(v[0] for v in bounds), min(v[1] for v in bounds)

def belt_length(C):
    d=40/pi
    return 2*sqrt(C*C-d*d)+80+2*d*asin(d/C)

def belt():
    C=37.83678151
    a=asin(40/(pi*C))
    return dict(center=C,span=C*cos(a),wrap=180-2*degrees(a),teeth=20*(pi-2*a)/(2*pi),
                length=belt_length(C),low=belt_length(C-1),high=belt_length(C+1))

def stop(slot,pin,radius):
    return degrees(asin((slot-pin)/(2*radius)))

def profile(deg,seconds,J,grav,drag,eff,rotor):
    # One joint only. Peaks of quintic rest-to-rest step. Gravity and acceleration
    # are combined pessimistically. Rotor/input pulley inertia is motor-side.
    speed=radians(deg)*1.875/seconds
    accel=radians(deg)*10/sqrt(3)/seconds**2
    inertial_mNm=J*accel*1000
    load=inertial_mNm+grav+drag
    required=RESERVE*(load/(RATIO*eff)+rotor*RATIO*accel*1e3)
    rpm=speed*RATIO*60/(2*pi)
    return dict(v=speed,a=accel,rpm=rpm,inertia=inertial_mNm,load=load,required=required)

def point(rows,pitch,yaw):
    m,x,y,z=rows['head']
    c,s=cos(radians(pitch)),sin(radians(pitch))
    yh=-35+(y+35)*c-(z-185)*s
    zh=185+(y+35)*s+(z-185)*c
    a,b=cos(radians(yaw)),sin(radians(yaw))
    f,x1,y1,z1=rows['fork']
    w,x2,y2,z2=rows['fixed']
    X,Y=m*x+f*x1,m*yh+f*y1
    total=m+f+w
    return (X*a-Y*b+w*x2)/total,(X*b+Y*a+w*y2)/total,(m*zh+f*z1+w*z2)/total

def stop_distance(velocity,accel,delay):
    return degrees(velocity*delay+velocity**2/(2*accel))

def footprint(groups,front,rear,half,slop,dyn,edge_height=1.5):
    # nominal pad centers, reduced by optional adverse inset per edge
    if not front+slop<rear-slop or not half>slop: raise ValueError('Invalid support bounds')
    rows=[point(groups,p,t) for p in sample(-8,8,.5) for t in sample(-15,15,.5)]
    m=sum(v[0] for v in groups.values())
    margins=[min(y for x,y,z in rows)-front, rear-max(y for x,y,z in rows),
             half+min(x for x,y,z in rows),half-max(x for x,y,z in rows)]
    return [(gap-slop,(gap-slop)*m*G/1000,((gap-slop)*m*G/1000/RESERVE-dyn)/(185+edge_height)) for gap in margins]

def analyze(args):
    parts=read(args.mass)
    if args.head:overlay(parts,args.head)
    if args.grams:
        parts.append(Part('Changed head payload','head',args.grams,0,args.y,args.z,0,0,0,0))
    groups={g:cog([p for p in parts if p.group==g]) for g in ('fixed','fork','head')}
    head=[p for p in parts if p.group=='head']
    m,x,y,z=groups['head']
    y+=35
    z-=185
    print('Mass model in g and mm, forward = negative Y')
    for g in groups:
        print(f'{g:6} mass %7.2f  XYZ %7.2f %7.2f %7.2f' % tuple(groups[g]))
    print('whole  mass %7.2f  XYZ %7.2f %7.2f %7.2f'%tuple(cog(parts)))
    print(f'Tilt axis relative CoG Y {y:+.3f}, Z {z:+.3f} mm')
    grav=max(abs(gravity(m,y,z,a)) for a in sample(-8,8))
    full=max(abs(gravity(m,y,z,a)) for a in sample(-10,12))
    print(f'Gravity mN m  +/-8 {grav:.3f}, -10 to +12 {full:.3f}, target <=7')
    print('Acceptable Y for +/-8 at current height  %+.3f through %+.3f mm'%pitch_band(m,z))
    if z>0: print('Gravity destabilizes neutral. Provide passive retention.')
    print('Equivalent Y pitch-axis shift to center the mass at neutral (mm)  %+.3f'%y)
    print('Neutral gravity slope %.5f N m/rad'%(m*z*G*1e-6))
    print('Static sensitivity within +/-8, individual changes only')
    for name,delta in [('Head - service cover',-3),('Face - crown mount',5),('Muzzle',5),('Provisional light',5),('Provisional light',10)]:
        p=next((v for v in head if v.name==name),None)
        if not p or p.m+delta<0:continue
        value=max(abs(gravity(m,y,z,a)+gravity(delta,p.y+35,p.z-185,a)) for a in sample(-8,8))
        print(f'{name:24} {delta:+} g  {value:.3f} mN m')
    jp=pitch_inertia(head)
    jy=max(yaw_inertia(parts,a) for a in sample(-8,8))
    print(f'Inertia in kg m^2  pitch {jp:.7f}  yaw max {jy:.7f}')
    print(f'Assumptions  eta {args.eff}  output drag {args.drag} mN m per axis  input inertia {args.rotor} kg m^2')
    print('Move              deg/s   rad/s2     rpm    J*a    load   motor for 2x reserve (torques mN m)')
    dyn=0
    limits={}
    for name,d,t,j,g,moving in [('Old poke return',12,.48,jp,grav,m),('Quiet tilt',12,1,jp,grav,m),('Quiet turn',15,1.6,jy,0,m+groups['fork'][0])]:
        a=profile(d,t,j,g,args.drag,args.eff,args.rotor)
        print(f"{name:16} {degrees(a['v']):6.1f} {a['a']:8.3f} {a['rpm']:7.2f} {a['inertia']:6.2f} {a['load']:6.2f} {a['required']:9.2f}")
        if name.startswith('Quiet'):
            limits[name]=a
            dyn=max(dyn,400*sqrt(moving/1000*j)*hypot(a['a'],a['v']**2))
    print(f'Estimated one-axis inertial tipping allowance {dyn:.2f} mN m at 400 mm bounding radius')
    print('Tray pad edge     gap mm  restoring mN m  force at tilt axis for 2x margin N')
    edges=footprint(groups,args.front,args.rear,args.half,args.inset,dyn)
    for name,v in zip(('front','rear','left','right'),edges):
        print(f'{name:16} %6.2f %15.2f %19.3f'%v)
    print(f'Rearward horizontal push at tag center (Z 86 mm) for 2x margin {(edges[1][1]/2-dyn)/87.5:.3f} N')
    print('Belt and stops')
    print('  '.join(f'{k} {v:.4f}' for k,v in belt().items()))
    print(f'Nominal pitch stop {stop(12.5,3,20):.3f} deg, yaw stop {stop(25,3,32):.3f} deg')
    for name in ('Quiet tilt','Quiet turn'):
        motion=limits[name]
        print(f"{name} stop from peak at {args.delay_ms:.1f} ms assumed delay  {stop_distance(motion['v'],motion['a'],args.delay_ms*.001):.2f} deg")
    # Illustrative viscous damping. For small angles a centered spring opposes
    # the inverted pendulum slope. Mechanical package and preload are unknown.
    slope=m*z*G*1e-6
    k=.040
    if k>slope:
        c=2*sqrt(jp*(k-slope))
        peak=limits['Quiet tilt']
        bias=max(abs(gravity(m,y,z,a)+k*radians(a)*1000) for a in sample(-8,8))
        spring=profile(12,1,jp,bias,args.drag+peak['v']*c*1000,args.eff,args.rotor)
        print(f'Spring study  k {k} N m/rad, small-angle critical damping {c:.5f} N m s/rad, motor with reserve {spring["required"]:.2f} mN m')
    else: print('Illustrative 0.040 N m/rad spring insufficient.')
    print('Planning estimates only. No motor release or confirmation of physical safety.')

def parse():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mass',type=Path,default=HERE/'mass.csv')
    p.add_argument('--head',type=Path,help='Override per-part mass with a Head.csv copy')
    p.add_argument('--grams',type=float,default=0,help='Add a point mass to the moving head')
    p.add_argument('--y',type=float,default=-79.05,help='added payload global Y, mm')
    p.add_argument('--z',type=float,default=134,help='added payload global Z, mm')
    p.add_argument('--eff',type=float,default=.75,help='assumed belt transmission efficiency')
    p.add_argument('--drag',type=float,default=3,help='output friction and cable torque, mN m')
    p.add_argument('--rotor',type=float,default=1e-6,help='input inertia, kg m^2')
    p.add_argument('--half',type=float,default=32,help='support half-width, mm')
    p.add_argument('--front',type=float,default=-25,help='front support Y, mm')
    p.add_argument('--rear',type=float,default=47,help='rear support Y, mm')
    p.add_argument('--delay-ms',type=float,default=50,help='assumed fault reaction time in ms')
    p.add_argument('--inset',type=float,default=0,help='move all pad support edges inward by this many mm')
    a=p.parse_args()
    if not all(isfinite(v) for k,v in vars(a).items() if k not in ('mass','head')) or not 0<a.eff<=1 or min(a.grams,a.drag,a.rotor,a.inset,a.delay_ms)<0:
        p.error('Expect finite numbers, nonnegative mass, drag, inertia and inset, 0 < efficiency <= 1')
    return a
if __name__=='__main__': analyze(parse())
