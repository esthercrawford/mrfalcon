from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
I=Image.new("RGB",(1600,795),"#f8f6f0");D=ImageDraw.Draw(I)
def f(sz,b=False):return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',sz)
ink="#182f43";teal="#166e69";rust="#ad4e29";blue="#5c7990"
def t(x,y,s,n=25,c=ink,b=False,a='la'):D.text((x,y),s,fill=c,font=f(n,b),anchor=a)
def ctr(x,y,s,n=25,c=ink):t(x,y,s,n,c,True,'mm')
def circ(p,r,fill,outline=None,w=2):
 x,y=p;D.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=outline,width=w)
def arrow(a,b,c):
 x,y=a;u,v=b;dx=u-x;dy=v-y;L=(dx*dx+dy*dy)**.5
 dx/=L;dy/=L;D.line((x,y,u,v),c,width=7)
 D.polygon([(u+8*dx,v+8*dy),(u-12*dx+10*dy,v-12*dy-10*dx),(u-12*dx-10*dy,v-12*dy+10*dx)],c)
t(40,20,'MR FALCON    /    BENCH REFERENCES',43,ink,True)
t(41,83,'Revision I   •   Dimensions in mm   •   Front is negative Y   •   Use arrows relative to the seated face.',24,blue)
D.line((800,132,800,753),'#c3cbd0',width=2)
t(40,144,'A    Foot pad layout',32,ink,True)
t(40,195,'Tray underside. Nose toward the bottom.',24)
s=4.85;X=370;Y=512
p=lambda x,y:(X+s*x,Y-s*y)
D.rounded_rectangle((*p(-43.5,56),*p(43.5,-32)),radius=s*13,fill='#e3e8e9',outline=ink,width=3)
for i in (-1,1):
 for y in (47,-25):circ(p(32*i,y),4*s,teal)
 for y in (47,-22):circ(p(22*i,y),3.5*s,'#f8f6f0',rust,4)
 for x in (7,38):
  for y in (-10,9,28):D.rectangle((*p(i*x-1.4,y+3),*p(i*x+1.4,y-3)),fill='#b0bdc5')
D.line((*p(-43,0),*p(43,0)),blue,width=1);D.line((*p(0,56),*p(0,-32)),blue,width=1)
for y,l in [(47,'Y +47'),(-25,'Y −25')]:t(74,p(0,y)[1],l,22,teal,True,'lm')
t(604,287,'Ø8 pad',23,teal,True);t(604,321,'X ±32',23,teal,True)
t(604,431,'Ø7 well',23,rust,True);t(604,465,'X ±22',23,rust,True)
t(604,501,'Y +47',22,rust);t(604,535,'Y −22',22,rust)
ctr(370,708,'FRONT',22,blue)
t(40,747,'4 mm compressed pad target. Check loaded contact.',23)
t(840,144,'B    Face insertion',32,ink,True)
t(840,195,'Top view of relative offsets. Direction diagram.',24)
a=(1440,670);b=(1440,468);c=(1060,468);d=(1060,300)
for m,n in [(a,b),(b,c),(c,d)]:arrow(m,n,teal)
for k,(x,y) in enumerate([a,b,c,d]):
 circ((x,y),24,ink);ctr(x,y,str(k+1),24,'white')
t(1400,660,'Start 6 right and 100 forward',24,ink,True,'ra')
t(1400,701,'Keep the face 1.5 above its seat.',23,blue,False,'ra')
t(1400,515,'Stop 7 forward',24,ink,True,'ra')
t(1400,560,'Keep X at +6.',22,blue,False,'ra')
t(1250,411,'Center X at 0',25,ink,True,'ma')
t(1250,501,'',23)
t(1105,259,'Move back 7 to Y = 0',24,ink,True)
t(1105,301,'Then lower 1.5 onto the bridge.',23,blue)
t(840,747,'Leave the crown screws and trim off during insertion.',23)
I.save(Path('../../../outputs/Falcon-Prep/build/Bench-map.png'));I.resize((800,398)).save('jig.png')
