from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1080,1050),'#f5f4ef'); d=ImageDraw.Draw(im)
ink='#152536';g='#00786b';a='#ffb44b';s='#c6d3de';w='white'
def t(x,y,v,z=30,c=ink):
 d.text((x,y),v,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',z),fill=c,anchor='mm')
def r(x,y,X,Y,c,k=0):d.rounded_rectangle((x,y,X,Y),k,c)
def o(x,y,R,c):d.ellipse((x-R,y-R,x+R,y+R),c)
def line(l,c,k=4):d.line(l,c,k)
t(540,52,'V2   /   Fitting the motor',46)
t(540,119,'1    Look into the recess. The motor sits behind it.',32,g)
r(170,157,910,577,ink,40);r(231,227,531,507,'#435568')
o(759,367,81,'#f5f4ef')
for i,j in [(1,1),(-1,1),(1,-1),(-1,-1)]:
 for k in range(0,140,20):line([(381+i*k,367+j*(141-k)),(381+i*(k+10),367+j*(131-k))],a,4)
for x,y in [(381,257),(381,477),(271,367),(491,367)]:
 r(x-16,y-13,x+16,y+13,s,13);o(x,y,10,ink)
o(381,367,82,s);o(381,367,71,ink);o(381,367,22,s)
t(713,221,'Motor outline',27,a);line([(584,221),(554,221),(459,304)],a)
t(753,494,'Bearing end',26,w)
t(540,633,'2    Side view   /   Start the M2 screws from above.',32,g)
r(170,788,910,838,ink);r(231,783,531,814,'#f5f4ef');r(299,805,463,839,'#f5f4ef');r(678,781,840,839,'#f5f4ef')
r(241,838,521,995,ink,9);r(240,838,522,862,s);r(301,823,461,838,s);r(361,738,401,831,s)
t(381,924,'MOTOR',32,w)
for x in [271,491]:
 r(x-10,704,x+10,754,'#566777');r(x-19,688,x+19,706,ink,4)
 line([(x,761),(x,803)],g,5);d.polygon([(x-10,791),(x,806),(x+10,791)],g)
t(626,735,'Shaft up',27);line([(407,754),(524,754),(555,735)],g,3)
t(786,892,'Flat face against motor',25);line([(521,838),(572,838),(617,891)],g)
t(782,955,'Keep wires clear',25,g)
im.save('Motor-V2.png');im.resize((432,420)).save('/tmp/motorcheck.png')
