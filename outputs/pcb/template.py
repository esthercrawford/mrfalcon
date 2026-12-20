from layout import *
s=['<svg xmlns="http://www.w3.org/2000/svg" width="160mm" height="125mm" viewBox="0 0 160 125"><rect width="160" height="125" fill="white"/><g font-family="Helvetica,Arial" fill="#183343">']
def txt(x,y,t,z=3):s.append(f'<text x="{x}" y="{y}" font-size="{z}">{t}</text>')
txt(8,10,'FALCON   /   A0     •     HEADER FIT CHECK',5)
txt(8,17,'Print on paper at 100%. Measure the reference line before using this template.')
s.append('<g transform="translate(9,27)"><rect width="54" height="57" fill="#f4f7f7" stroke="black" stroke-width=".18"/>')
for r,i,x,y,n,h,d in pads:
 s.append(f'<circle cx="{x}" cy="{y}" r="{d/2}" fill="{"#bc5321" if i==1 else "#144c5b"}"/><circle cx="{x}" cy="{y}" r="{h/2}" fill="white"/>')
 if i==1:txt(x+.7,y-1,r,1.1)
s.append('</g>')
for i,t in enumerate(['Top view   /   orange marks pin 1','J1 and J2    ESP32-S3','22 pins per row, 25.40 mm apart','Antenna above, USB below','J3 and J4    Pitch driver','J5 and J6    Yaw driver','8 pins per row, 15.24 mm apart','EN upper left, VS upper right','Compare disconnected parts only.']):txt(72,32+6*i,t)
s.append('<path d="M9 92v4m0-2h50m0-2v4" stroke="black" stroke-width=".2"/>')
txt(9,101,'50 mm reference');txt(9,114,'Review only. Confirm the module dimensions and connector orientation before fabrication.')
open('Paper-fit.svg','w').write(''.join(s)+'</g></svg>')
