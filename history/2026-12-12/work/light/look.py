import json, numpy as np, trimesh as tm
for k,n,c,g,v,f in json.load(open('work/prep/buildstudy/I/model.json')):
 if k not in ['v772','v686']: continue
 m=tm.Trimesh(v,f)
 for x in [0,20]:
  sec=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
  print(k,x)
  for p in [sec.vertices]:
   a=p[(p[:,1]<-58)&(p[:,2]<147)]
   if len(a)>0:print(np.round(a[::max(1,len(a)//10)][:,1:],1).tolist())
