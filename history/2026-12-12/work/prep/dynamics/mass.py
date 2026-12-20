from pathlib import Path
import csv,json,math,numpy as np,cadquery as cq
d=Path('work/route')
out=Path('outputs/Falcon-Prep/dynamics')
src={r['Part']:r for r in csv.DictReader(open(out.parent/'checks/Head.csv'))}
def tab(k,n,g,c,q,j,v):
 if n in src:
  r=src[n]; m=float(r['Estimated g']);xyz=[float(r[f'{a} mm']) for a in 'XYZ']; basis=r['Basis']
  if k not in ['light','wire','v780'] and m>0:
   print(n, round(v*1e-3-float(r['Solid cm3']),3),np.round(np.array(xyz)-c,3))
 elif n in ['REF_P_motor','REF_Y_motor']:m,basis=50.,'motor assumption'
 elif n in ['REF_Y_upper625','REF_Y_bearing','REF_P_bearing','REF_P_left625']:m,basis=5.,'bearing assumption'
 elif 'M2' in n:m,basis=.28,'with thread estimate'
 elif 'limit_pin' in n:m,basis=1.,'with head estimate'
 elif 'belt' in n:m,basis=.5,'straight span only'
 elif 'lock' in n or 'T' in n and n.endswith('T'):m,basis=v*2.7e-3,'Al proxy'
 elif n.startswith('REF'):m,basis=v*7.85e-3,'steel proxy'
 elif n[0].isdigit():m,basis=v*1.27e-3*.65,'PETG 65% effective'
 else:m,basis=v*1.24e-3*(.8 if n.startswith('Chest') else .45),'PLA %s effective'%('80%' if n.startswith('Chest') else '45%')
 if n not in src:xyz=c
 if m<=0:return
 rows.append([k,n,['fixed','fork','head'][g],basis,*[round(float(x),6) for x in [m,*xyz,j[0,0],j[1,1],j[2,2],j[1,2]]]])
rows=[]
for k,n,rgb,g,v,f in json.loads((d/'model.json').read_text()):
 if k=='v780':
  j=(np.eye(3)*np.sum(np.array([31,15,4])**2)-np.diag([31**2,15**2,4**2]))/5
  a=math.radians(-34);R=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
  tab(k,n,g,[0,-87.05,126],None,R@j@R.T,0)
  continue
 q=cq.Shape.importBrep(str(d/(k+'.brep')))
 vol=q.Volume()
 j=np.array(cq.Shape.matrixOfInertia(q))/vol
 assert np.min(np.linalg.eigvalsh(j))>-1e-5,(k,n,j)
 tab(k,n,g,np.array(q.Center().toTuple()),q,j,vol)
tab('light','Provisional light',2,None,None,np.diag([38,150,190]),0)
tab('wire','Provisional leads',2,None,None,np.diag([100,100,100]),0)
for sign in [-1,1]:
 rows.append(['M3','Pitch clamp bolt '+str(sign),'head','M3x16 added estimate',1.16,9*sign,-43,180,32,32,3,0])
rows.append(['M3','Yaw clamp bolt','fork','M3x16 added estimate',1.16,-3,-10,89,3,32,32,0])
with open(out/'mass.csv','w') as f:
 w=csv.writer(f);w.writerow(['id','part','group','basis','g','x','y','z','Jxx_mm2','Jyy_mm2','Jzz_mm2','Jyz_mm2']);w.writerows(rows)
