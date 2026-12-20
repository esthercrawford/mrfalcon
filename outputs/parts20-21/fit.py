import numpy as np,struct
from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1400,880),'#f4f7fa')
d=ImageDraw.Draw(im)
def label(x,y,s,size,col='#153248'):
 d.text((x,y),s,font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',size,1),fill=col,anchor='mm')
def load(name):
 return np.fromfile(name+'.stl',dtype='3f4,(3,3)f4,u2',offset=84)['f1'].astype(float)
a=load('20-Pitch-Clamp')[:,:,[2,1,0]]*[-1,1,1]+[17,0,13.8]
b=load('21-Head-Bridge')+[0,6,37.6]
def draw(x,lift):
 tris=[]
 for obj,color in [(a,[50,140,161]),(b+[0,0,lift],[255,163,53])]:
  u=obj[:,1]-obj[:,0];v=obj[:,2]-obj[:,0];n=np.cross(u,v);n/=np.linalg.norm(n,axis=1)[:,None]
  z=obj@np.array([-.48,-.80,.46])
  pts=obj@np.array([[.86,-.24],[-.516,-.4],[0,-.88]])*9+[x,595]
  for i in np.where(np.sum(n*[-.48,-.80,.46],axis=1)>0.001)[0]:
   c=tuple(np.clip(np.array(color)*(.55+.52*(n[i]@[-.37,-.56,.81])),0,255).astype(int))
   tris.append((z[i].mean()+100*int(color[0]==255),pts[i],c))
 for _,t,c in sorted(tris,key=lambda p:p[0]): d.polygon(list(map(tuple,t)),fill=c,outline=c)
label(350,42,'1    Line up the two holes',33)
label(1050,42,'2    Rest the bridge on top',33)
draw(350,10);draw(1050,0)
label(1050,125,'21   Head bridge',26,'#a55705')
label(1050,800,'20   Pitch clamp',26,'#13677c')
label(350,812,'Slit faces forward, toward the nose',25)
im.save('fit.png')
