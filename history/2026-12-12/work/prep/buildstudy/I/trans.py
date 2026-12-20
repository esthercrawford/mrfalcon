import cadquery as cq, numpy as np, json, re, ast,sys
from pathlib import Path
d=Path('I')
s=Path('I/source.fs').read_text()
names=dict(re.findall(r'entities":(v\d+),"propertyType":PropertyType.NAME,"value":"([^"]+)"',s))
rgb={k:[float(i) for i in x.split(',')] for k,x in re.findall(r'entities":(v\d+),"propertyType":PropertyType.APPEARANCE,"value":color\(([^)]+)\)',s)}
def boxF(p,w,r,a):
 q=cq.Workplane("XY").box(*w)
 if r:q=q.edges('|'+('XYZ'[np.argmax(a)])).fillet(r)
 return q.val().translate(p)
def rod(p,w,l,a):return cq.Solid.makeCylinder(w/2,l,tuple(np.array(p)-np.array(a)*l/2),a)
def subF(q,arr):return q.cut(*arr)
def joinF(arr):return arr[0].fuse(*arr[1:])
def moveF(q,a):return a(q)
def rotationAround(line,deg):
 pt,ax=line
 return lambda q:q.rotate(pt,tuple(np.array(pt)+np.array(ax)),deg)
def oval(rows,side,r):
 wires=[]
 for z,x,y,w,h in rows:
  pl=cq.Plane('YZ' if side else 'XY') if False else ('YZ' if side else 'XY')
  wp=cq.Workplane(pl,origin=(z,x,y) if side else (x,y,z))
  wires.append(wp.ellipse(w-r,h-r).val())
 return cq.Solid.makeLoft(wires)
E=dict(vector=lambda *p:p,seat=16.2,grip=5.05,pilot=2.6,wall=2.6,aft=6.95,true=True,false=False,line=lambda *p:p,transform=lambda p:lambda q:q.translate(p),boxF=boxF,rod=rod,subF=subF,joinF=joinF,moveF=moveF,rotationAround=rotationAround,oval=oval)
groups=[re.search('const '+g+r'=qUnion\(\[([^\]]+)',s)[1].split(',') for g in ['yokeSet','headSet','headSkin']]
for line in s.splitlines():
 m=re.search(r'const (v\d+|web)=(\w+)\(context,id\+"\w+",(.+)\);',line)
 if m:
  key,fn,arg=m.groups()
  if key=='v778':
   E[key]=cq.Workplane('XY').sphere(1).val().transformGeometry(cq.Matrix([[31,0,0,0],[0,15,0,0],[0,0,4,0]]))
   continue
  arg=re.sub(r'qCreatedBy\(id\+"(\w+)",EntityType.BODY\)',r'\1',arg).replace('definition.gap/millimeter','.45').replace('definition.aperture/millimeter','21.6').replace('*millimeter','').replace('*degree','')
  obj=ast.parse(fn+'('+arg+')',mode='eval')
  assert not any(isinstance(n,(ast.Attribute,ast.Subscript,ast.Lambda)) for n in ast.walk(obj))
  try:E[key]=eval(compile(obj,'C','eval'),{'__builtins__':{}},E)
  except:print(key,fn,arg[:65]);raise
  if key in names:print(key,names[key],len(E[key].Solids()),round(E[key].Volume(),1),flush=True)
 m=re.search(r'opBoolean\(context,id\+"(trimv\d+)".*?qUnion\(\[(v\d+),(v\d+)\]',line)
 if m:E[m[1]]=E[m[2]].intersect(E[m[3]])
 m=re.search(r'opPattern\(context,id\+"(v\d+)".*"entities":(v\d+)',line)
 if m:E[m[1]]=E[m[2]]
objs=[]
for k,n in names.items():
 q=E[k]
 if k in groups[2]:q=q.translate((0,6.95,0))
 g=2 if k in groups[1] else 1 if k in groups[0] else 0
 q.exportBrep(str(d/(k+'.brep')))
 v,f=q.tessellate(.09,.19)
 objs.append([k,n,rgb[k],g,np.round([p.toTuple() for p in v],3).tolist(),f])
(d/'model.json').write_text(json.dumps(objs,separators=(',',':')))
