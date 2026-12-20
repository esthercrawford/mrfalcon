from pathlib import Path
p=Path('work/drive')
s=Path('work/route/optpath.py').read_text()
s=s[:s.index('meshes={}')]+s[s.index('# Control vertices'):s.index(' best=1e6;hit=')]
s=s.replace('import numpy as np','import numpy as np').replace("d=Path('work/route')","d=Path('work/drive')")
s+='''
 pp=c(np.linspace(0,t[-1],int(t[-1]/.3)+2))
 def gap(points,pitch,delta):
  x,yy,z=points.T
  if pitch:
   x,yy,z=185-z,yy+35,x+17
  yy=yy-37.83678151-delta
  local=np.stack([(x+yy)/np.sqrt(2),(yy-x)/np.sqrt(2),z-28.5],axis=1)
  D=np.abs(local)-[10,10,13.5]
  sd=np.minimum(D.max(axis=1),0)+np.linalg.norm(np.maximum(D,0),axis=1)
  return sd.min()-rad
 pitchLocal=tm.transform_points(pp,np.linalg.inv(matrix(y,0)))
 return [round(float(min(gap(pp,False,delta) for delta in [-1,0,1])),3),round(float(min(gap(pitchLocal,True,delta) for delta in [-1,0,1])),3)]
opt={}
with open('outputs/Falcon-Prep/drive/Cable.csv','w') as fp:
 w=csv.writer(fp);w.writerow(['Trial branch','Nod','Turn','Yaw motor box gap mm','Pitch motor box gap mm'])
 for n in paths:
  rows=[]
  for p in range(-8,9,2):
   for y in range(-15,16,3):
    v=sample(n,p,y);rows.append(v);w.writerow([n,p,y]+v)
  print(n,np.min(rows,axis=0))
'''
(p/'rcalc.py').write_text(s)
s=(p/'drive.fs').read_text()
frag=Path('work/route/offset.frag').read_text().replace('v252,yokeSet','v252,yokeSet,upperAssembly,followers[1]')
q='''
const allPitch=qUnion([v100,v122,v290,v298,v306,v314]);
const allYaw=qUnion([v81,v94,v286,v294,v302,v310]);
const supportGear=qUnion([v27,v45,v78,v81,v84,v89,v94,v100,v106,v114,v122,v125,v126,v129,v132,v150,v161,v195,v198,v199,v202,v205,v206,v218,v224,v233,v239,v248,v252,v261,v264,v267,v270]);
for(var ktest=0;ktest<2;ktest+=1){
 const mt=id+("toolCheck"~ktest);
 const signTest=ktest==0?-1:1;
 const rearLine=rod(context,mt+"tool",vector(signTest*32,39,99.8),4,100,vector(0,0,1));
 println(["rear",ktest,evDistance(context,{"side0":rearLine,"side1":qUnion([v81,v94,v224,v239])}).distance/millimeter]);
}
for(var itest=0;itest<11;itest+=1){
 const movStep=itest<4?1:10;
 opTransform(context,id+("r"~itest),{"bodies":v443,"transform":transform(vector(0,movStep,0)*millimeter)});
 println(["rear cover",itest,evDistance(context,{"side0":v443,"side1":allYaw}).distance/millimeter]);
}
'''+frag
(p/'access.fs').write_text(s.split('const parts=qBodyType')[0]+q+'\n}, {"gaugeOnly"'+s.split('}, {"gaugeOnly"')[-1])
