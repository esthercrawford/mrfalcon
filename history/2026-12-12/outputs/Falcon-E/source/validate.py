exec(open('assembly.py').read().split('for n,c,g,v,f in json.load')[0])
for n,c,g,k,v,f in json.load(open('model.json')):
 put(n,c,g,mesh(v,f),k)
tests=[(-10,0),(0,0),(12,0),(-10,-15),(-10,15),(12,-15),(12,15),(6,8),(6,-8)]
for p,y in tests:
 moved=[(n,g,k,pose(a,g,p,y)) for n,(c,g,a,k) in pieces.items()]
 boxes=np.array([a.bounding_box() for n,g,k,a in moved])
 bad=[]
 for i,(n,g,k,a) in enumerate(moved):
  lo=boxes[i,:3];hi=boxes[i,3:]
  for j in np.flatnonzero(((np.minimum(hi,boxes[:,3:])-np.maximum(lo,boxes[:,:3]))>.002).all(axis=1)):
   if i>=j:continue
   m,h,w,b=moved[j]
   if g==h or (k=='outer' and w=='outer'):continue
   vol=(a^b).volume()
   if vol>.03:bad.append([n,m,round(vol,3)])
 print('Nod',p,'Yaw',y,bad,flush=True)
