import cadquery as cq,json,numpy as np,base64
a=cq.Assembly.load('Falcon-B.step')
out=[]
for n,q in a.objects.items():
 if q.obj is None:continue
 points,faces=q.obj.moved(q.loc).tessellate(.1,.22)
 p=np.array([x.toTuple() for x in points])
 out.append([n,list(q.color.toTuple())[:3],base64.b64encode(np.round(p[np.array(faces)]*100).astype('<i2').tobytes()).decode()])
print(len(out),p.min(0),p.max(0),out[2][:2])
open('../../work/mesh.json','w').write(json.dumps(out))
