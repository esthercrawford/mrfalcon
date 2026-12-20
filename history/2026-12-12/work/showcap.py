from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1320,620),'#f3f5f7');d=ImageDraw.Draw(im)
navy='#162638';teal='#00766b';gold='#ffbc45'
def label(x,y,s,size=27,b=True,col=navy):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if b else '')+'.ttf',size)
 d.text((x,y),s,font=f,fill=col,anchor='mm')
def circle(x,y,r,c,o=None,w=2):d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=o,width=w)
def rect(x,y,w,h,r,c,o=None):d.rounded_rectangle((x-w//2,y-h//2,x+w//2,y+h//2),r,fill=c,outline=o,width=4)
def bearing(x,y):
 for r,c in [(82,'#11161a'),(80,'#c4cbd0'),(72,'#717a80'),(68,'#d8dee2'),(48,'#878f97'),(43,'#353c41'),(39,'#bfc5c8'),(26,navy),(23,'#f3f5f7')]:circle(x,y,r,c)
def holder(x):
 rect(x-175,310,135,180,2,'#272b31');rect(x-15,310,330,360,40,'#272b31');bearing(x,310)
 for y in [190,430]:circle(x,y,14,'#101318',gold,3)
def cap(x,on):
 rect(x,310,210,330,40,'#394455','#36c7af')
 if on:bearing(x,310)
 circle(x,310,75,'#f3f5f7' if not on else None,'#394455',5)
 for y in [190,430]:
  circle(x,y,32,'#171d26',gold,4);circle(x,y,18,'#f3f5f7' if not on else '#080d12','#737e87')
for i,(x,t) in enumerate([(220,'Keep the tab left'),(660,'Flip and turn 90°'),(1100,'Lay the cap on top')]):
 rect(x,310,420,590,28,'white');label(x,68,str(i+1)+'   '+t,29)
holder(256);cap(660,False);holder(1136);cap(1136,True)
for x,t,u in [(220,'Bearing facing up','Leave the holder flat.'),(660,'Recesses facing up','Look for the two wide rims.'),(1100,'Holes lined up','Keep the center open.')]:
 label(x,532,t,26,True,teal);label(x,570,u,23,False)
im.save('outputs/Falcon-Prep/retention/Cap-fit.png')
