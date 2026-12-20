from PIL import Image,ImageDraw,ImageFont
import struct
p='./history/2026-12-12/outputs/Falcon-Prep/neck/'
im=Image.new('RGB',(1440,830),'#f1f5f8');d=ImageDraw.Draw(im)
def label(x,y,s,n=30):
 d.text((x,y),s,fill='#17324a',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),anchor='mm')
def mesh(x,y,k,dy=None):
 faces=[]
 for name,shift in [('12-Idler',0),("13-Cap",dy+52 if dy!=None else None)]:
  if shift==None:continue
  for a in struct.iter_unpack('<12fH',open(p+name+'.stl','rb').read()[84:]):
   if a[2]<=0:continue
   z=sum(a[5:12:3])/3
   c=('#009788' if True else '#ffac23') if shift else ('#142a41' if z>8 else '#637992' if z>6 else '#a8bacc')
   if shift and min(a[3:12:3])>14:c='#ffac23'
   faces.append((z+(6.4 if shift else 0),[(x+k*a[i],y-k*(a[i+1]+shift)) for i in (3,6,9)],c))
 for z,pts,c in sorted(faces):d.polygon(pts,c,c)
for i,(title,sub) in enumerate([('1   Rails facing you','Long leg down'),('2   Slide down','Thin arm outside right rail'),('3   Check the latch','Holes aligned • gently tug up')]):
 x=i*480
 panel=Image.new('RGB',(460,800),'white');old=d;d=ImageDraw.Draw(panel)
 if i==0:mesh(320,240,5.4)
 if i==1:
  mesh(220,535,9,33)
  d.line((220,333,220,403),'#008578',9);d.polygon([(201,395),(239,395),(220,420)],'#008578')
 if i==2:
  mesh(221,390,10,.00001);d.ellipse((349,391,425,486),outline='#ec8600',width=6)
 d.rectangle((0,710,460,800),'white');label(230,46,title);label(230,756,sub,26)
 im.paste(panel,(x+10,15));d=old
im.save('outputs/Falcon-fit.png')
