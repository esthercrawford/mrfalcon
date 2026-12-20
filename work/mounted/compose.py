from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1920,1100),'#edf2f7');d=ImageDraw.Draw(im)
def label(x,y,t,n,c='#152d47',a='mm'):
 d.text((x,y),t,fill=c,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),anchor=a)
def call(x,y,x2,y2,t):
 d.line((x,y,x,y2-32,x2,y2-32),fill='#09837d',width=4)
 d.ellipse((x-8,y-8,x+8,y+8),fill='#0ab3a6',outline='white',width=3)
 label(x2,y2,t,28)
label(42,56,'Mr. Falcon    /    Part 11 with the belt drive',46,a='lm')
for i,(n,t) in enumerate([('out','Outside • belt side'),('in','Inside • motor side'),('top','From above')]):
 x=24+i*632
 d.rounded_rectangle((x,113,x+608,1000),22,'white')
 label(x+304,168,t,34)
 a=Image.open('work/mounted/'+n+'.png').convert('RGBA');a=a.resize((608,round(a.height*608/a.width)),Image.Resampling.LANCZOS)
 im.paste(a,(x,212 if i!=2 else 260),a)
call(196,515,161,633,'Large pulley')
d.line((396,444,396,275,425,275),fill='#09837d',width=4);d.ellipse((388,436,404,452),fill='#0ab3a6',outline='white',width=3);label(425,244,'Small pulley',28)
call(897,514,1030,650,'Motor')
call(1122,456,1122,558,'Shaft')
call(1478,608,1418,863,'Cap 14')
call(1668,653,1734,863,'Belt')
label(960,1050,'Blue is bracket 11. Orange is cap 14, tucked behind the large pulley. Hardware is shown schematically.',29)
im.save('outputs/Falcon-part-11-mounted.jpg',quality=96,subsampling=0)
