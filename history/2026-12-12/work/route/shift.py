import trimesh as t,json, numpy as np,sys
model=json.load(open('work/prep/buildstudy/I/model.json'))
m=t.collision.CollisionManager();q=t.collision.CollisionManager()
for k,n,c,g,v,f in model:
 if g==1 or k in 'v114 v199 v202 v205 v218 v825 v828 v252'.split():m.add_object(k,t.Trimesh(v,f))
 elif g==2 and k not in 'v553 v514 v528 v542 v556 v755 v758 v761 v255 v258'.split():q.add_object(k,t.Trimesh(v,f))
for x in [-10,-6,-3,0,2,4,6,8,10,12]:
 for y in [0,4,8,11,14,18,22,26,32,36,42,54,72]:
  for k in q._objs.keys():q.set_transform(k,t.transformations.translation_matrix([x,-y,1]))
  a,b,hits=m.in_collision_other(q,return_names=True,return_data=True)
  if a:print(x,y,b,np.round(hits[0].point,2),np.round(hits[-1].point,2))
