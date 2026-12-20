from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1800,970),'#f0f5fa');d=ImageDraw.Draw(im)
ink='#132b42';teal='#006859';blue='#1c55aa'
def t(x,y,s,n=26,c=ink,b=True,a='mm'):
 d.text((x,y),s,font=ImageFont.truetype('Arial Bold.ttf' if b else 'Arial.ttf',n),fill=c,anchor=a)
def box(x,y,w,h,c,r=8):d.rounded_rectangle((x,y,x+w,y+h),r,c)
def dot(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
t(65,67,'Falcon 1    /    Two eyes',46,ink,True,'lm')
t(65,129,'USB unplugged   •   Number 1 at the bottom   •   Use the right side of the center gap',31,blue,True,'lm')
box(55,196,1690,586,'white',26)
for x,name in [(243,'Eye pin'),(540,'Eye 2'),(750,'Eye 1'),(960,'Bridge'),(1310,'Other end of bridge')]:t(x,251,name,32)
for x,k in zip([540,645,750,855,960],'edcba'):t(x,309,k,30,blue)
box(438,291,26,460,'#dce5ef')
for i,(label,pin,c) in enumerate([('RST','13','#8658b6'),('DC','9','#265dcc'),('SDA','11','#008764'),('SCL','12','#ecb500'),('GND','GND','#273644'),('VCC','3V3','#d7343f')]):
 y=367+i*70;n=36-i
 dot(125,y,16,c);t(177,y,label,31,ink,True,'lm')
 box(488,y-28,524,56,'#eef4f7',14)
 for x,k in zip([540,645,750,855,960],'EDCBA'):
  if k in 'DB':dot(x,y,9,'#b4c5d5')
  else:t(x,y,k+str(n),30)
 t(1065,y,str(n),28,blue)
 d.line((1120,y,1230,y),c,9);dot(1230,y,9,c)
 t(1270,y,'Falcon 1    '+pin,31,ink,True,'lm')
box(55,810,1690,119,'#162f47',22)
t(102,870,'CS    •    Separate wires',33,'#ffb965',True,'lm')
t(667,870,'Eye 1   →   GPIO 10        |        Eye 2   →   GPIO 14',33,'white',True,'lm')
im.save('outputs/Falcon-Two-Eyes.png')
im.resize((900,485)).save('work/pair-preview.png')
