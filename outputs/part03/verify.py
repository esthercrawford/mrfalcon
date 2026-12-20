import math,re,zipfile,glob
z=zipfile.ZipFile(glob.glob('*gcode.3mf')[0])
assert z.testzip() is None
s=z.read('Metadata/plate_1.gcode').decode()
layers=re.split(r'; layer num/total_layer_count: \d+/98\n',s)[1:]
assert len(layers)==98
for i,l in enumerate(layers,1):
 for u in l.split('; FEATURE: ')[1:]:
  if not u.startswith('Support'):continue
  pts=[(float(x),float(y)) for x,y in re.findall(r'^G[123] X([.\d]+) Y([.\d]+) .*?E[.\d]+',u,re.M)]
  if pts: print(i,u.splitlines()[0],min(pts),max(pts),min(y for x,y in pts),max(y for x,y in pts))
# Center of straight slot, area of two circular segments
R,d=1.85,1.25
min_contact=2*(R*R*math.acos(d/R)-d*math.sqrt(R*R-d*d))
seats=[float(l.split()[-1]) for l in open('checks.txt') if l.startswith('M2 head')]
assert len(seats)==12 and min(seats)>=min_contact
print('Minimum nominal head overlap vs analytical slot',min(seats),min_contact)
