p='design.py'
s=open(p).read().replace('i*31,-78','i*41,-78').replace('fillet(r-.2)','fillet(r-4.8)')
s=s.replace("add('01_tub'", """base=union(base,*[c(i*16,-53,14,8,24) for i in S])
base=cut(base,*[c(i*16,-53,23,2.6,12) for i in S])
shelf=cut(b(0,-51,27.5,40,18,3,3),*[c(i*16,-53,27,3.5,8) for i in S],*[b(i*8,-51,27,3,9,8) for i in S])
add('08_switch_shelf',shelf)
ref('speaker_space',c(0,-36,13,40,20),'ink')
add('01_tub'""")
# avoid speaker rim touching post, lower shelf to 25 to suit button
s=s.replace("0,-36,13,40,20","0,-33,13,40,20").replace('i*16,-53,14,8,24','i*16,-53,13,8,20').replace('i*16,-53,23,2.6,12','i*16,-53,20,2.6,12').replace('0,-51,27.5,40','0,-51,24.5,40').replace('i*16,-53,27,3.5','i*16,-53,24,3.5').replace('i*8,-51,27,3','i*8,-51,24,3')
s=s.replace("add('24_drop_", """ear=cut(ear,b(i*62,0,168,26,38,50,16,'X').cut(*[c(i*69,j*10,172,11,30,X) for j in S]))
 add('24_drop_""")
s=s.replace("if not m.is_volume or len(m.split())!=1:print(\"ERROR\",n,m.is_watertight,len(m.split()))","assert m.is_volume and len(m.split())==1,n")
s=s.replace("assy.export('Falcon-B.step')","""# Belt outside envelope between tangent points, trimmed at flange envelopes
for i in S:
 t=math.asin((60-20)/(pi*C))
 p1=np.array([i*cos(t),sin(t)])*60/pi
 p2=np.array([i*cos(t),sin(t)])*20/pi+[0,C]
 path=to(turn(b(0,0,55,1.6,float(np.linalg.norm(p2-p1)),6),Z,i*math.degrees(t)),*((p1+p2)/2),0)
 path=cut(path,c(0,0,55,42.1,20),c(0,C,55,16.1,20))
 ref('Y_belt'+str(i),path,'ink')
 ref('P_belt'+str(i),mount(path),'ink',1)
assy.export('Falcon-B.step')""")
s=s.replace("print('done')","print('neutral checked',len(parts)*(len(parts)-1)//2)")
open(p,'w').write(s)
