from PIL import Image,ImageDraw,ImageFont
import math
im=Image.new('RGB',(1630,1120),'#f8fafc');d=ImageDraw.Draw(im)
ink='#182c40'
def txt(x,y,msg,n=28,col=ink,anchor='mm'):
 d.text((x,y),msg,fill=col,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),anchor=anchor)
def add(f,x,y):
 a=Image.open('work/puzzle/'+f+'.png').convert('RGBA'); im.paste(a,(x,y),a)
def arrow(x,y,u,v,col):
 a=math.atan2(v-y,u-x)
 for c,w,l in [('white',11,23),(col,6,18)]:
  d.line((x,y,u,v),c,w)
  d.polygon([(u+math.cos(a)*w/2,v+math.sin(a)*w/2)]+[(u-l*math.cos(a+t),v-l*math.sin(a+t)) for t in [-.55,.55]],c)
def label(x,y,t,c):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',27)
 w=d.textlength(t,font=f)/2+15
 d.rounded_rectangle((x-w,y-23,x+w,y+22),12,c)
 txt(x,y,t,27,'white')
d.rounded_rectangle((1100,15,1610,550),25,'#e8eff5')
d.rounded_rectangle((1100,565,1610,1100),25,'#e8eff5')
add('spread',5,5);add('motor',1100,55);add('idler',1100,610)
txt(42,52,'Mr. Falcon   /   Neck assembly',43,ink,'lm')
txt(1355,51,'Together • motor side',29)
txt(1355,600,'Together • idler side',29)
orange='#a54c07'
label(260,118,'13   Cap',orange);label(734,200,'14   Cap',orange)
label(335,572,'12   Idler','#006e64');label(870,649,'11   Motor side','#155888')
label(564,904,'10   Base','#37475f')
txt(107,421,'625 bearing',25);txt(943,601,'625 bearing',25)
arrow(129,355,224,376,ink);arrow(870,518,764,495,ink)
arrow(208,236,208,299,orange);arrow(640,327,640,399,orange)
for x,y,u,v in [(365,700,455,719),(409,670,497,689),(744,778,652,759),(786,750,696,730)]:arrow(x,y,u,v,ink)
d.line((36,955,1062,955),'#cad6df',3)
txt(46,1000,'1   Seat the bearings from the outside. Slide both caps down.',30,ink,'lm')
txt(46,1060,'2   Fit the legs against the base. Use two M3 × 12 screws per side.',29,ink,'lm')
im.save('outputs/Falcon-neck-assembly.png')
