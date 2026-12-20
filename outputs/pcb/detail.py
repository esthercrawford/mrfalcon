# Board frame +x up, +y aft, components toward starboard
B={'PCB':box(41.4,-4,10,1.6,57,54),'trimmed pins':box(40.25,-4,10,1.15,57,54),'ESP radio':box(54.2,-13,9,4.8,69,30),'pitch':box(43,1.8,39.5,14,21.5,18.8),'yaw':box(43,29.8,39.5,14,21.5,18.8),'speaker':c.Solid.makeCylinder(14,10,(0,-47,57),(0,1,0)),'mic':box(-53,15,30,13,18,18),'amp':box(-54,-5,20,14,18,22)}
for i,y in enumerate([7.6,32.5]):
 B['M'+str(i+1)]=box(43,y+5.7-2-4,59,14,10,5)
 B['C'+str(i+1)]=c.Solid.makeCylinder(2.5,11,(43,2.95+28*i-4,52.25),(1,0,0))
for x in [1.8,27.2]:B['socket'+str(x)]=box(43,-3.5,10+x-1.27,11.2,56,2.54)
for j,y in enumerate([11,21,31]):B['U'+str(j+1)]=box(43,y-4-5.5,15.19,10.6,7.5,11.7)
B['P1']=box(43,19.5,59,14,12,5)
B['audio tails']=box(43,33,15,7,4,16)
B['aux tails']=box(43,38,15,7,4,16)
B['eye tails']=box(43,45,15,7,4,18)
# B['USB service only']=box(53,56,15,7,19,18)
B['wire bend M1']=box(57,7.3,59,4,10,5)
B['wire bend P1']=box(57,19.5,59,4,12,5)
B['wire bend M2']=box(57,32.2,59,3.2,10,5)
for key in B:
 if key=="speaker":continue
 B[key]=B[key].translate((-1.6 if key in ["mic","amp"] else -1.8,0,0 if key in ["mic","amp"] else -.25))
for i,(name,b) in enumerate(B.items()):
 for n,d in list(B.items())[:i]:
  if b.intersect(d).Volume()>.001:print('internal',n,name,flush=True)
