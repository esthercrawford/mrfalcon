import json,ctypes as C,numpy as np
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
base=Path('../../../outputs/Falcon-Prep/build')
P=C.c_void_p
R=C.CDLL('./z.dylib').render
R.argtypes=[C.c_int,C.c_int,C.c_int,P,P,P,P]
R.restype=None
M={int(k[1:]):(np.array(vertices),np.array(tris),np.array(rgb)) for k,name,rgb,g,vertices,tris in json.load(open('I/model.json'))}
def view(ids,eye,W,H,offsets={}):
 w,h=W*2,H*2
 n=np.array(eye);n=n/np.linalg.norm(n)
 u=np.cross([0,0,1],n);u=u/np.linalg.norm(u)
 v=np.cross(n,u)
 T=[];C=[]
 for k in ids:
  x,f,rgb=M[k]
  points=((x+np.array(offsets.get(k,(0,0,0))))@np.stack([u,-v,n],axis=1))[f]
  normals=np.cross(points[:,1]-points[:,0],points[:,2]-points[:,0])
  normals=normals/np.maximum(1e-6,np.linalg.norm(normals,axis=1))[:,None]
  normals*=np.sign(normals[:,2,None])
  bright=np.clip(normals@np.array([-.32,-.73,.58]),-.25,1)
  light=.63+.46*bright
  if k in (27,45,78,150,161,195,218,252):rgb=np.array([.26,.43,.56])
  if k in (624,709):rgb=np.array([.84,.36,.20])
  if k in (608,693):rgb=np.array([.12,.48,.47])
  if k in (224,233,239,248):rgb=np.array([.99,.43,.18])
  T.extend(points);C.extend(((rgb*.89+.11)*light[:,None])*255)
 T=np.array(T);C=np.ascontiguousarray(np.clip(C,0,255),dtype='uint8')
 low=T.min(axis=(0,1));high=T.max(axis=(0,1))
 scale=min(w/(high[0]-low[0]),h/(high[1]-low[1]))*.95
 T=(T-(low+high)/2)*scale+[w/2,h/2,0]
 T=np.ascontiguousarray(T,dtype='float32')
 depth=np.full((h,w),-1e7,dtype='float32')
 out=np.full((h,w,3),[246,244,239],dtype='uint8')
 R(w,h,len(T),T.ctypes.data,C.ctypes.data,depth.ctypes.data,out.ctypes.data)
 edges=np.maximum(np.abs(np.diff(depth,axis=0,prepend=-1e7)),np.abs(np.diff(depth,axis=1,prepend=-1e7)))
 mask=edges>scale*1.5
 out[mask]=.45*out[mask]+.55*np.array([32,54,68])
 return Image.fromarray(out).resize((W,H),Image.Resampling.LANCZOS)
def font(size,bold=False):
 return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',size)
panels=[]
def panel(title,label,detail,ids,eye,offsets={}):
 img=Image.new('RGB',(780,690),'#f6f4ef');d=ImageDraw.Draw(img)
 d.text((32,22),title,font=font(34,True),fill='#172f41')
 d.text((32,75),label,font=font(23),fill='#435b6c')
 d.line((32,116,748,116),fill='#d5d5d5',width=2)
 img.paste(view(ids,eye,740,490,offsets),(20,122))
 d.text((32,632),detail,font=font(22,True),fill='#8f4326')
 panels.append(img)
panel('01   Yaw stack','Seat motors and bearings before fitting belts.','4 × M2 per motor   /   keep set screws accessible',
 [27,78,81,84,89,94,224,239,125,45,126,151,129,132],(.95,-1.45,1.1),{27:(0,0,-28),45:(0,0,30),125:(0,0,30),151:(0,0,30),132:(0,0,30)})
panel('02   Pitch assembly','A dry fit with the rod checks cheek alignment.','Clamp first   /   fit pitch stop before adding face',
 [150,161,195,100,106,114,122,198,199,202,205,206,218,233,248,252,825,828,822,285,293,301,309],(1.1,-1.7,.88),{252:(0,0,10)})
panel('03   Displays from inside','Install screens, then pads and retaining straps.','4 × M3 × 8   /   check glass clearance before torque',
 [686,608,693,624,709,627,637,712,722,634,644,719,729],(-.65,1.65,.38),{**{k:(0,36,0) for k in [608,693,627,637,712,722]},**{k:(0,65,0) for k in [624,709]},**{k:(0,83,0) for k in [634,644,719,729]}})
panel('04   Head service','Keep the crown clear until both screws seat.','2 × M3 × 16 at crown   /   4 × M3 × 16 at rear',
 [686,553,514,528,542,556,255,258,252,218,745,752,772,776,755,758,761,608,693,647,650,653,732,735,738],(1,-1,.7),{**{k:(0,0,52) for k in [755,758,761]},553:(0,64,0),**{k:(0,96,0) for k in [514,528,542,556]},255:(0,0,38),258:(0,0,38)})
img=Image.new('RGB',(1620,1570),'#fff');d=ImageDraw.Draw(img)
d.text((22,14),'MR FALCON    /    ASSEMBLY ACCESS',font=font(45,True),fill='#172f41')
d.text((22,75),'Revision I   •   CAD study   •   Selected parts moved apart for visibility. Verify assembly paths on the bench.',font=font(25),fill='#435b6c')
for i,p in enumerate(panels):img.paste(p,(20+800*(i%2),132+710*(i//2)))
img.save(base/'Assembly.png');img.resize((810,785)).save('map.png')
