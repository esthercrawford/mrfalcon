from pathlib import Path
import re
d=Path('work/route')
s=Path('work/prep/H.fs').read_text().replace("FalconH","FalconI").replace("falconH","falconI")
def change(i,a,b):
 global s
 line=next(l for l in s.splitlines() if 'const v'+str(i)+'=' in l)
 assert a in line, (i,line)
 s=s.replace(line,line.replace(a,b))
for n,a,b in [(442,'-138.2','-137.8'),(444,'162.2','161.8'),(497,'-161.2','-160.8'),(499,'139.2','138.8')]:change(n,a,b)
for n in [11,12,13,14,404,406,408,410,413,414,415,416,557,558,560,561,563,564,566,567]:
 change(n,'26.0,','22.0,')
 if n in [404,406,408,410]:change(n,'vector(11.0,','vector(9.4,')
 if n>550:
  if n%3==2:change(n,',8.5)',',9.5)')
  else:change(n,',1.3),5.6,2.4',',2.0),5.6,3')
def rod(n,p,dia,h,a=(0,0,1)):
 return f' const v{n}=rod(context,id+"v{n}",vector{p},{dia},{h},vector{a});\n'
def join(i,n1,n2):
 return f' const v{i}=joinF(context,id+"v{i}",[v{n1},v{n2}]);\n'
def name(n,t):
 return f''' setProperty(context,{{"entities":v{n},"propertyType":PropertyType.NAME,"value":"{t}"}});
 setProperty(context,{{"entities":v{n},"propertyType":PropertyType.APPEARANCE,"value":color(0.72,0.75,0.81)}});
'''
def add(n,code):
 global s
 s=s.replace(f' const v{n}=',code+f' const v{n}=')
for j,(x,y) in enumerate([(-22,-22),(-22,47),(22,-22),(22,47)]):add(27,rod(801+j,(x,y,2),7,3))
change(27,'[v7,','[v801,v802,v803,v804,v7,')
s=s.replace('vector(0,-6,206),vector(24,20,12)','vector(3,-8,205.5),vector(16,18,11)')
# Install side stop screws with minor diameter proxy in pilot and full diam projecting pin
for old,a,origin,tag in [(151,(0,0,1),(0,32,69),'yaw'),(206,(1,0,0),(-30,-35,205),'pitch')]:
 def pt(size):return tuple(i+j*size for i,j in zip(origin,a))
 n=810 if old==151 else 815
 code=rod(n,pt(-1.5),5.6,3,a)+rod(n+1,pt(2.5),2.5,5,a)+rod(n+2,pt(10.5),3,11,a)+f' const v{old}=joinF(context,id+"v{old}",[v{n},v{n+1},v{n+2}]);'
 s=re.sub(r' const v'+str(old)+r'=rod.*?;',code,s).replace('REF_'+tag+'_limit_pin','REF_'+tag+'_stop_M3x16')
code=rod(820,(0,-10,89),2.5,16,(1,0,0))+rod(821,(-9.5,-10,89),5.6,3,(1,0,0))+join(822,820,821)+name(822,'REF yaw pinch M3x16')
for i,x in [(823,-9),(826,9)]:code+=rod(i,(x,-43,183),2.5,16)+rod(i+1,(x,-43,173.5),5.6,3)+join(i+2,i,i+1)+name(i+2,f'REF pitch pinch M3x16 {x}')
s=s.replace('const headSet=qUnion([',code+'const headSet=qUnion([v825,v828,').replace('const yokeSet=qUnion([','const yokeSet=qUnion([v822,')
(d/'I.fs').write_text(s)
change(210,'12.0,16.0,7.0','12.0,12.5,7.0')
def box(n,p,w,r,a):
 return f' const v{n}=boxF(context,id+"v{n}",vector{p},vector{w},{r},vector{a});\n'
for i,y in [(831,-12),(832,2)]:add(161,box(i,(-27.5,y,150),(11,2.6,4.8),1,(1,0,0)))
change(161,'[v158','[v831,v832,v158')
add(78,box(833,(-12,-28.5,36.5),(24,5,15),2,(0,1,0))+join(834,68,833))
for i,x in [(835,-19.5),(836,-4.5)]:add(78,box(i,(x,-28.5,35),(2.6,10,4.8),1,(0,1,0)))
change(78,'v68,[','v834,[v835,v836,')
(d/'I.fs').write_text(s)
