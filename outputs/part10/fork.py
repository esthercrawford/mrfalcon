from PIL import Image,ImageDraw,ImageFont
import numpy as np
im=Image.new('RGB',(1280,920),'#f5f8fb');d=ImageDraw.Draw(im)
ink='#193448';L='#237994';R='#674ca0';A='#bc440b'
def txt(x,y,s,n=28,c=ink):d.text((x,y),s,font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',n,1),fill=c,anchor='mm')
txt(640,46,'Neck fork   /   4 × M3 × 12 mm',40)
for s,path,col in [(-1,'../../history/2026-12-12/outputs/Falcon-Prep/neck/12-Idler.stl',L),(1,'../part11/11-Motor.stl',R)]:
 t=np.fromfile(path,dtype='3f4,(3,3)f4,u2',offset=84)['f1']
 x=640+365*s
 for tri in t:d.polygon([(x+(a-35*s)*3,205-b*3) for a,b,z in tri],fill=col)
 txt(x,93,'12   Opposite side' if s<0 else '11   Motor side',26,col)
 for u in (x-30,x+30):d.ellipse((u-11,446,u+11,468),outline=A,width=5)
txt(640,245,'Outside faces')
txt(640,292,'Use the two circled holes',24,A)
txt(640,324,'at the foot of each upright.',24,A)
d.line((80,505,1200,505),'#b3c6d5',2)
txt(640,543,'Looking down at the joint',29)
d.rounded_rectangle((524,579,756,670),14,ink)
d.rounded_rectangle((560,602,720,632),7,'#f5f8fb')
d.rectangle((490,660,790,876),ink)
d.ellipse((625,753,655,783),fill='white')
d.rectangle((636,767,644,876),'white')
txt(640,705,'10',32,'white')
txt(640,900,'FRONT  •  slit toward you',20)
for s,c in [(-1,L),(1,R)]:
 x=640+s*165
 d.rectangle((x-15,660,x+15,876),c)
 txt(x,636,'12' if s<0 else '11',23,c)
 for y in [708,828]:
  def rect(a,b,h,color):d.rectangle((min(640+s*a,640+s*b),y-h,max(640+s*a,640+s*b),y+h),color)
  rect(105,184,8,'white');rect(189,280,3,A)
  d.polygon([(640+s*187,y),(640+s*205,y-11),(640+s*205,y+11)],A)
  rect(293,365,9,A);rect(365,383,17,A)
  for i in range(298,364,8):d.line((640+s*i,y-9,640+s*(i+5),y+9),'#ffe4bc',2)
 txt(640+s*375,768,'2 screws',24,A)
im.save('fork.png')
