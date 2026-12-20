import numpy as np,trimesh as t,json
M={k:t.Trimesh(v,f) for k,n,c,g,v,f in json.load(open('work/prep/buildstudy/I/model.json')) if k in ['v445','v443']}
manager=t.collision.CollisionManager()
for k,v in M.items(): manager.add_object(k,v)
for z in [0]:
 for x in [30,31,32,33]:
  for y in [-26,-25,-24,-23,47]:
   r=4
   pad=t.creation.cylinder(radius=r,height=4,sections=90).apply_translation([x,y,.5])
   deck=13-r-np.hypot(max(0,x-30.5),max(0,abs(y-12)-31))
   mount=np.hypot(x-22,min(abs(y+22),abs(y-47)))-r-3.5
   wall=manager.min_distance_single(pad)
   print(x,y,*(round(float(d),3) for d in [deck,mount,wall,min(deck,mount,wall)]))
