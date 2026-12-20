from pathlib import Path
p=Path('work/route/fastpath.py');s=p.read_text()
s=s.replace('-19,-5,150','-18.7,-5,150').replace('-19,-8,141','-18.4,-8,141').replace('-29,-49,222],[1,1,-26,-50,222','-26,-51,219').replace('-26,-12,228','-23,-12,226').replace('15,-51,230','14,-50,230')
s=s.replace(" c=si.CubicSpline(t,xyz,bc_type='natural')",""" if n in ('trunk','pitch'):
  from scipy.optimize import brentq
  vec=np.zeros_like(xyz)
  if n=='pitch':vec[:,1]=[0,.34,.96,.83,.34,0,0];goal=106.0
  else:vec[:,0]=[0,.21,.66,1,.67,.24,0,0];goal=127.5
  def fit(k):
   x=xyz+k*vec
   t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(x,axis=0),axis=1))]
   return t,si.CubicSpline(t,x,bc_type='natural')
  def residual(k):
   t,c=fit(k)
   return np.linalg.norm(np.diff(c(np.linspace(0,t[-1],120)),axis=0),axis=1).sum()-goal
  t,c=fit(brentq(residual,0,50))
 else:c=si.CubicSpline(t,xyz,bc_type='natural')""")
Path('work/route/harness.py').write_text(s)
