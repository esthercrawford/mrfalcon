from PIL import Image,ImageDraw,ImageFont
import subprocess as sp,numpy as np
from pathlib import Path
d=Path('work/eyes')
w,h=1280,720
raw=np.frombuffer(sp.check_output([str(d/'pixels'),'--raw']),dtype='<u2').reshape((320,2,192,192))
def font(name,size):return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+name+'.ttf',size)
big=font('Georgia',45);small=font('Arial Bold',17);subtitle=font('Arial',22);label=font('Arial Bold',18)
ink='#37252a';wine='#812b40';cream='#fffaf1'
# Static vector illustration around the projected pixel windows.
bg=Image.new('RGB',(w,h),'#d2ac91');g=ImageDraw.Draw(bg)
def gradient(box,start,end):
 x,y,X,Y=box
 for j in range(82):
  q=j/81;rgb=tuple(int(a*(1-q)+b*q) for a,b in zip(start,end))
  g.ellipse((x+(X-x)*q*.43,y+q*(Y-y)*.28,X-(X-x)*q*.54,Y-(Y-y)*q*.69),fill=rgb)
gradient((-330,-384,1610,1180),(144,105,88),(202,163,138))
gradient((32,-378,1248,1060),(209,164,125),(255,242,219))
for side in [-1,1]:
 x=640+side*300
 for i in range(10):
  g.ellipse((x-121+i,180+i,x+121-i,422-i),fill=(228-5*i,195-6*i,163-6*i))
 g.ellipse((x-108,193,x+108,409),fill=(32,28,24))
 for l,col in [(7,'#ce9c72'),(0,'#ffefd7')]:
  for k in range(-105,106):
   a=k/105
   y=142+38*a*a+side*a*9+l;u=x+k;r=int(18*(1-a*a)**.65+1)
   g.ellipse((u-r,y-r,u+r,y+r),fill=col)
gradient((346,380,934,815),(226,194,161),(255,247,230))
for side in [-1,1]:
 for j in range(3):
  x=640+side*(157+15*j)
  g.line((x,469+j*29,x+53*side,479+j*32),fill='#c59874',width=4)
g.line((640,453,640,569),fill='#6d4935',width=6)
for x in range(82):
 r=1-x/82
 g.ellipse((550+x,411+int(.6*x),730-x,492-int(.35*x)),fill=(48+int(30*r),32+int(20*r),29+int(15*r)))
g.polygon([(565,472),(715,472),(662,520),(641,526),(619,520)],fill='#392527')
g.ellipse((560,436,720,497),fill='#392527')
g.ellipse((592,426,654,436),fill='#735453')
g.rounded_rectangle((44,36,302,78),21,fill=cream)
g.text((173,57),'MR FALCON   /   EYES',font=small,fill=wine,anchor='mm')
g.rectangle((0,578,w,720),fill=cream)
sections=[(0,'Blink','The upper lid leads. Both eyes reopen together.'),(1250,'Listening','His pupils widen and lift toward you.'),(3650,'Thinking','A quick glance up and to the side.'),(6000,'Poke poke','Two little dips follow his signature nod.'),(11300,'Goodnight','The lids settle into two soft curves.'),(13750,'Wake up','A slow open, then one last blink.')]
black=np.array([32,28,24],dtype=np.uint8)
o='outputs/Falcon-Prep/console/Eyes.mp4'
p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','20','-i','-','-an','-c:v','libx264','-threads','4','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',o],stdin=sp.PIPE)
for i,pair in enumerate(raw):
 im=bg.copy();t=i*50
 for side,eye in zip([-1,1],pair):
  rgb=np.stack([((eye>>11)&31)*8,((eye>>5)&63)*4,(eye&31)*8],-1).astype('uint8')
  patch=Image.fromarray(rgb).resize((244,260),Image.Resampling.BILINEAR)
  # project board with center 27.9 mm from midline; aperture centered at 30 mm
  left=640+side*279-122
  im.paste(patch,(left,171),Image.fromarray((np.any(np.array(patch)!=black,axis=2)*255).astype('uint8')))
 g=ImageDraw.Draw(im);index=max(j for j,s in enumerate(sections) if t>=s[0]);_,title,desc=sections[index]
 g.text((58,635),title,font=big,fill=ink,anchor='lm')
 g.text((59,683),desc,font=subtitle,fill='#755c52',anchor='lm')
 g.text((1220,637),f'0{index+1}  /  06',font=label,fill=wine,anchor='rm')
 g.text((1220,683),'Firmware preview   ·   20 fps',font=subtitle,fill='#755c52',anchor='rm')
 g.rectangle((0,574,w,579),fill='#e4ccb7');g.rectangle((0,574,w*(i+1)/320,579),fill=wine)
 if i in (0,15,92):im.resize((640,360)).save(d/(str(i)+'.png'))
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0
