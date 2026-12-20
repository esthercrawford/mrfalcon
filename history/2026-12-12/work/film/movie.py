from gpu import *
import subprocess
timing=json.load(open('timing.json')) if os.path.exists('timing.json') else [[i*10,(i+1)*10,[[0,0],[i*10+5]]] for i in range(12)]
cards=[
('Mr Falcon','A desk lamp with a familiar face.','10.7 in tall    /    9 in wide','Two axes    /    Stationary paws'),
('Inside the shell','107 modeled objects, including\nspace reserved for components.','Cream    /    Outer shell','Slate    /    Load-bearing frame'),
('The base','The electronics sit between\nfour mounting posts.','Green    /    Controller','Blue    /    Motor drivers'),
('The first belt','The motor turns the small pulley.\nThe big one turns the shaft.','20 teeth    /    Motor pulley','60 teeth    /    Output pulley'),
('Turning','A pair of bearings supports the\nvertical shaft.','The fork carries the head','15° left    /    15° right'),
('Nodding','The second motor rides on\nthe fork and tilts the head.','10° up    /    12° down','Pivot moved 35 mm forward'),
('The eyes','Two displays would sit behind\nthe curved face.','Proposed spacing    /    60 mm','Ordered board    /    31 mm'),
('The light','A warm light fits beneath\nthe muzzle.','Aluminum spreads the heat','Check brightness on the page'),
('The shell','The collar hides the seam.\nThe sleeve covers the neck.','Fit and clearance study','Hollow ears keep weight down'),
('Wall power','The tag doubles as a button.','Tap    /    Light on or off','Hold    /    Change brightness'),
('Voice mode','The laptop supplies the mic,\nspeaker and network connection.','“Hey Falcon, a little brighter.”','Local controller limits motion'),
('First build','What we need to verify before\nprinting the full enclosure.','Balance   /   Cables   /   Noise','Next test    /    Light on paper')]
def font(n,z):return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+n+'.ttf',z)
def overlay(i,b):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 ink='#243948';red='#843749';muted='#485f6b'
 def put(x,y,t,f='Arial',sz=26,c=ink):d.multiline_text((x,y),t,font=font(f,sz),fill=c,spacing=11)
 put(82,65,'MR FALCON     /     CAD WALKTHROUGH','Arial Bold',19,red)
 put(82,247,f'{i+1:02d}    /    12','Arial Bold',21,red)
 title,body,ta,tb=cards[i]
 put(79,294,title,'Georgia',min(76,int(880/len(title))))
 put(83,416,body,'Arial',29,muted)
 d.line((83,540,494,540),fill='#C8C6BF',width=2)
 put(82,576,(ta,tb)[b],'Arial Bold',23,red)
 put(82,802,'DESIGN REVIEW     •     REV E','Arial Bold',17,muted)
 put(82,835,'Simulated motion and lighting' if i not in [1,2,3,4,5,8] else 'Illustrative assembly sequence','Arial',19,muted)
 return im.tobytes()
def ease(x):
 x=max(0,min(x,1));return x*x*x*(10-15*x+6*x*x)
def trans(x=0,y=0,z=0):
 a=np.eye(4);a[:3,3]=x,y,z;return a
def rot(a,axis=0,center=(0,0,0)):
 c,s=cos(rad(a)),sin(rad(a));r=np.eye(4);r[:3,:3]=[[1,0,0],[0,c,-s],[0,s,c]] if not axis else [[c,-s,0],[s,c,0],[0,0,1]]
 r[:3,3]=center-r[:3,:3]@center;return r
def group(n,k):
 if k=='outer':return 9
 if n.startswith(('01','REF_Controller','REF_Driver','REF_Sink','USB','REF_USB','REF_Port')):return 0
 if n.startswith(('REF_Y_upper','REF_Y_lock77','REF_yaw','02','10','11','12','REF_Cheek','REF_pitch')) or (n.startswith('REF_Deck') and int(n[-1])>3):return 2
 if n.startswith(('03','REF_Y_','REF_Deck','REF_Motor_Y')):return 1
 if n.startswith(('REF_Display','Optical')):return 4
 if n.startswith(('LED','Luminaire','REF_Heat')):return 5
 if n.startswith(('Speaker','Switch','REF_Speaker','REF_Switch')):return 6
 return 3
info=[(n,g,k,group(n,k),np.array(offset[n])) for n,g,k in names]
mats=np.ones((len(names),5,4),'f4')
markers={"REF_Y_60T":-2,"REF_Y_20T":-3,"REF_P_60T":-4,"REF_P_20T":-5,"Tag":3}
last=None
def scene(i,u):
 global last
 def E(l=0,h=1):return ease((u-l)/(h-l))
 def seq(*args):return args[0]+sum((b-a)*E(t,v) for a,t,b,v in zip(args[::2],args[1::2],args[2::2],args[3::2]))
 a,e,span,focus,sh,powr,turn,nod,explode= .56,.19,344,(0,-8,134),1,.85,0,3,0
 if i==0:
  a=.98-.52*E();turn=seq(0,.36,13,.57,-12,.77,0,.97);nod=seq(3,.27,-8,.5,10,.73,2,.95);span=364-26*E()
 if i==1:
  explode=E(.03,.6);span=338+645*explode;focus=(0,-8,134);a=.46-1.03*E(.01,.58)+.13*E(.64,1);e=.19+.16*E();sh=1-explode;nod=2*(1-explode)
 if i==2:a=-.85+1.24*E();e=.63+.47*E();focus=(0,12,24);span=170-28*E();powr=0
 if i==3:a=.85-1.46*E();e=.49+.76*E(.21,.83);span=182-42*E();focus=(0,12,43);turn=14*sin(2*pi*E(.3,.92));powr=0
 if i==4:a=-.89+.49*E();e=.37-.15*E();focus=(0,-3,88+24*E(.05,.6));span=240+68*E(.1,.56);turn=seq(0,.46,15,.63,-15,.84,0,.998);powr=0
 if i==5:a=-.77-.74*E(.05,.59)+.33*E(.65,1);e=.22-.16*E();span=190-40*E();focus=(0,-19,181);nod=seq(0,.15,-10,.36,12,.61,-7,.84,0,1);powr=0;sh=0
 if i==6:a=-.74+.74*E(.04,.61);e=.14-.14*E();span=215-20*E(.28,1);focus=(0,-40,187);nod=0;sh=0;powr=0
 if i==7:a=-1.23+.74*E();e=-.12-.31*E();span=138+28*E();focus=(0,-83,134);nod=0;sh=0;powr=E(.45,.76)
 if i==8:a=-.86+1.44*E();e=.25-.12*E();span=620-281*E(.33,.96);nod=0
 if i==9:a=.64-.39*E();e=-.17+.12*E();span=220+123*E(.24,.64);focus=(0,-42+34*E(.24,.64),96+38*E(.24,.64));powr=E(.25,.29)-.82*E(.43,.67)
 if i==10:a=.25-.93*E();powr=.18+.82*E(.33,.55);turn=seq(0,.16,12,.38,0,.66);nod=seq(3,.1,-7,.35,3,.65)
 if i==11:a=-.68+1.33*E();span=344+14*E()+145*sin(pi*E(.02,.46));nod=seq(3,.48,-9,.68,6,.84);turn=seq(0,.38,-14,.61,0,.84)
 start,end,ts=timing[i];switch=(ts[1][0]-start)/(end-start)
 key=(i,int(u>=switch))
 if last!=key:hud.write(overlay(*key));last=key
 yaw=rot(turn,1);pitch=yaw@rot(nod,0,(0,-35,185))
 transforms=[np.eye(4),yaw,pitch]
 for j,(n,g,k,h,d) in enumerate(info):
  m=transforms[g];x=y=z=0;on=True
  if i==1:x,y,z=(d+np.array([0,0,134]))*explode
  if i==2:
   on=h==0
   if n.startswith('REF_Controller'):z=80*(1-E(.05,.36))
   if n.startswith(('REF_Sink','REF_Driver')):z=100*(1-E(.3,.56))
   if n.startswith(('REF_USB','USB','REF_Port')):z=105*(1-E(.51,.76))
  if i==3:
   on=h<2
   if h==1:z=86*(1-E(0,.28)) if n in ['03_yaw_deck','REF_Y_motor'] or 'M2' in n else 118*(1-E(.13,.41))
  if i==4:
   on=h<3
   if h==2:
    z=100*(1-E(.015,.21)) if n.startswith(('02','REF_Y','REF_yaw','REF_Deck')) else 160*(1-E(.17,.44))
  if i==5:
   on=h<=3
   if h==3:
    if n in ['REF_P_20T','REF_P_60T','REF_P_belt1','REF_P_belt-1']:x=53*(1-E(0,.22))
    if n.startswith(('21','Crown','REF_Crown')):z=44*(1-E(.09,.29))
  if i==6:
   on=h in (3,4) or n=='Crown' or 'Brow' in n or n[:2] in ['L2','R2']
   if h==3:on=False
   if n=='Crown' or 'Brow' in n:z=192*(1-E(.28,.54))
   if n.startswith('REF_Display'):y=-47*(1-E(.09,.32))
   if n[:2] in ['L2','R2']:on=u>.47;y=-58*(1-E(.47,.66));z=-130*(1-E(.47,.61))
  if i==7:
   on=h==5 or n in ['Light','Lip','Nose','Muzzle','Mouth']
   if n in ['Mouth','Muzzle','Nose']:z=94*(1-E(.39,.73))
   if n in ['Lip','Light']:z=-59*(1-E(.28,.55))
   if n=='LED bar':z=-20*(1-E(.05,.28))
  if i==8 and h==9:
   if g==0:
    t=1-E(.015,.4);x,y,z=(d+np.array([0,0,134]))*t*.58
    if n=='Chest':x,y,z=-206*t,0,0
    elif n=='Collar' or n=='Neck sleeve':x,y,z=162*t,0,50*t
   else:
    t=1-E(.34,.66)
    if 'Ear' in n:x=(1 if n[0]=='R' else -1)*233*(1-E(.51,.77))
    elif n.startswith('Tuft'):z=186*(1-E(.65,.9))
    elif n in ['Muzzle','Nose','Light','Lip','Mouth']:y=-185*(1-E(.58,.83))
    else:z=212*t
  if i==11 and h==9:
   x,y,z=d*(.14*sin(pi*E(.02,.46)))
  if n=='REF_Y_20T':m=rot(turn*3,1,(0,37.8368,0))
  if n=='REF_P_20T':m=yaw@rot(nod*3,0,(0,2.8368,185))
  mats[j,:4]=m.T
  mats[j,3,:3]+=(x,y,z) if on else (5000,5000,5000)
  mats[j,4]=[1,1,1,2 if n=='Light' else 1 if any(k in n for k in ['Pupil','Eye','Nose']) else -1 if k=='core' or n in ['Chest','Tag','Collar'] else 0]
  if n in markers:mats[j,4,3]=markers[n]
 return draw(mats,a,e,focus,span,sh,powr,(start+u*(end-start))/timing[-1][1])
if __name__=='__main__':
 preview=Image.new('RGB',(1440,1080))
 for i in range(12):
  pic=Image.frombytes('RGBA',(W,H),scene(i,.72),'raw','RGBA',0,-1)
  preview.paste(pic.resize((480,270)),(i%3*480,i//3*270))
 preview.save('preview.jpg',quality=92)
 t=time.time()
 for i in range(40):scene(0,i/40)
 print('fps',40/(time.time()-t))
