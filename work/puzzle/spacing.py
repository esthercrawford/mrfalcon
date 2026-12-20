from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1460,740),'#f5f8fc');d=ImageDraw.Draw(im)
navy='#172d46'
def label(x,y,t,n=30,c=navy):
 d.text((x,y),t,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),fill=c,anchor='mm')
def dim(x,y,z,t):
 d.line((x,y,z,y),fill=navy,width=3)
 for i in [x,z]:d.line((i,y-13,i,y+13),fill=navy,width=4)
 label((x+z)/2,y-29,t,26)
label(730,49,'Front view   •   Center the rod over part 10',40)
dim(130,156,1330,'100 mm rod')
for x in [130,1330]:d.line((x,166,x,294),fill='#adb8c6',width=2)
dim(130,249,430,'25 mm');dim(430,249,1030,'50 mm inside gap');dim(1030,249,1330,'25 mm')
for x,c in [(370,'#008a7d'),(1030,'#20649d')]:
 d.rounded_rectangle((x,268,x+60,645),6,c)
for x in [356,1044]:
 d.rectangle((x,287,x+60,402),'#7f8fa3');d.rectangle((x,303,x+60,384),'#40546b')
for x in [325,1106]:d.rectangle((x,288,x+29,400),'#f19024')
d.rectangle((130,330,1330,359),'#99aabc');d.rectangle((130,336,1330,342),'#deecf6')
d.rectangle((430,534,1030,662),'#37475f')
label(730,596,'10   •   Base',34,'white')
label(226,479,'12   Idler side',29,'#00796d');label(1245,479,'11   Motor side',29,'#165f98')
label(1241,399,'Large pulley here',23)
d.line((1241,380,1241,355),navy,3)
label(730,706,'Measure from the flat inside faces. The bearings and caps take up part of each 25 mm end.',25)
im.save('outputs/Falcon-rod-spacing.jpg',quality=96,subsampling=0)
