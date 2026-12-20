from pathlib import Path
s=Path("work/route/harness.py").read_text()
s=s.replace('1,.84,-15,-6,214','1,.84,-15,-7,212').replace('1,1,-23,-12,226','1,1,-23,-14,225').replace('14,-50,230','12,-51,229')
s=s.replace("  t,c=fit(brentq(residual,0,50))","""  t,c=fit(brentq(residual,0,50))
  if n=='pitch':
   from scipy.optimize import minimize
   U=np.linspace(0,t[-1],121)
   z0=c(t)
   rot=matrix(y,0)[:3,:3]
   def poly(w):
    z=z0.copy()
    z[1:-1]+=w.reshape((-1,3)) @ rot.T
    return si.CubicSpline(t,z,bc_type='natural')
   def err(w):
    spline=poly(w)
    return np.linalg.norm(np.diff(spline(U),axis=0),axis=1).sum()-goal
   def cost(w):
    poly1=poly(w);u=poly1(U,1);v=poly1(U,2)
    norm=np.linalg.norm(np.cross(u,v),axis=1)/np.linalg.norm(u,axis=1)**3
    return np.mean((norm*16)**6)+np.sum(w*w)*.002
   if p not in opt:
    solve=minimize(cost,np.zeros(15),method='SLSQP',bounds=[(-1,1),(-3,3),(-3,3)]*5,constraints={'type':'eq','fun':err},options={'maxiter':40})
    opt[p]=solve.x
   c=poly(opt[p])""")
s=s.replace('rows=[];neutral={}','opt={};rows=[];neutral={}')
s=s.replace("d/'route","d/'better")
Path('work/route/optpath.py').write_text(s)
