import zipfile,glob,re,collections,math
z=zipfile.ZipFile(sorted(glob.glob('*gcode*3mf'))[-1]);assert z.testzip()==None
x=y=h=H=F=0;feat='';start=False
stats=collections.Counter();seams=collections.Counter();speeds=collections.Counter()
for l in z.read('Metadata/plate_1.gcode').decode().splitlines():
 if l.startswith('; Z_HEIGHT:'):h=float(l.split()[-1])
 if l.startswith('; LAYER_HEIGHT:'):H=round(float(l.split()[-1]),3)
 if l.startswith('; FEATURE:'):feat=l[11:];start=True
 if not l.startswith(('G1 ','G2 ','G3 ')):continue
 p={i:float(j) for i,j in re.findall(r'([XYFE])(-?[.0-9]+)',l.split(';')[0])}
 F=p.get('F',F)
 if p.get('E',0)>0 and ('X'in p or 'Y'in p) and feat in ('Outer wall','Top surface'):
  stats[feat,H]+=1
  if h>25:speeds[feat,round(F/60)]+=1
  if feat=='Outer wall' and start and h>25:
   r=math.hypot(x-127.5,y-125.5)
   seams['cut edges' if max(abs(x-128),abs(y-128))>29.8 else 'eye wall' if abs(r-10.8)<.8 else 'other',round(y/5)*5]+=1
  start=False
 x=p.get('X',x);y=p.get('Y',y)
print(stats.most_common(9),speeds.most_common(8),seams.most_common(15))
