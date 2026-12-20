from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGB',(1440,790),'#f7f9fb')
a=Image.open('work/puzzle/pair.png');im.paste(a,(0,90),a)
d=ImageDraw.Draw(im)
for x,title,sub,c in [(360,'12   •   Left bracket','Rectangular opening in the long leg','#006959'),(1080,'11   •   Right bracket','Four screw holes around the motor opening','#145592')]:
 for y,t,n in [(65,title,43),(736,sub,29)]:d.text((x,y),t,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',n),fill=c,anchor='mm')
im.save('outputs/Falcon-bracket-match.jpg',quality=96)
im.resize((720,395)).save('/tmp/checkpair.jpg')
