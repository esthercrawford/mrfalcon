import re,sys
s=open('work/prep/live.fs').read()
q=''
names=dict(re.findall(r'entities":(v\d+),"propertyType":PropertyType.NAME,"value":"([^"]+)"',s))
if sys.argv[1]=='mass':
 for v in re.search('const headSet=qUnion\\(\\[(.*?)\\]',s)[1].split(','):
  q+=f'println(["{names[v]}",evVolume(context,{{"entities":{v}}})/millimeter^3,evApproximateCentroid(context,{{"entities":{v}}})/millimeter]);\n'
 q+='''println(evBox3d(context,{"topology":headSet,"tight":true}));
 println(evBox3d(context,{"topology":yokeSet,"tight":true}));'''
elif sys.argv[1]=='access':
 for i in [-1,1]:
  for j in [-1,1]:
   x=i*(27.9+j*22.7*.93969262-10*.34202014)
   y=-76+j*22.7*.34202014+10*.93969262
   tag='driver'+str(i+1)+str(j+1)
   q+=f'''const {tag}=rod(context,id+"{tag}",vector({x-i*0.34202014*50},{y+0.93969262*50},194),4,100,vector({-i*.34202014},.93969262,0));
 println(["{tag}",evDistance(context,{{"side0":{tag},"side1":qUnion([v686,v608,v693,v624,v709,v634,v644,v719,v729])}}).distance/millimeter, evDistance(context,{{"side0":{tag},"side1":qUnion([yokeSet,v218,v114,v199])}}).distance/millimeter]);'''
 for i in [1,2]:
  q+=f'''const crown{i}=rod(context,id+"crown{i}",vector({i*20-30},-29,266),5,62,vector(0,0,1));
 println(["crown{i}",evDistance(context,{{"side0":crown{i},"side1":v686}}).distance/millimeter,evDistance(context,{{"side0":crown{i},"side1":qUnion([v755,v758,v761])}}).distance/millimeter]);'''
else:
 start,end,step,axis,group,other=(-10,12,2,'pivot','headSet','yokeSet') if sys.argv[1]=='pitch' else (-15,15,3,'turn','yokeSet','fixedSkin')
 if axis=='pivot':group='headSkin'
 q+=f'''for(var ii=0;ii<={(end-start)//step};ii+=1) {{
 const a={start}+ii*{step};
 opTransform(context,id+("at"~ii),{{"bodies":{group},"transform":rotationAround({axis},(ii==0?{start}:{step})*degree)}});
 println([a,evDistance(context,{{"side0":{group},"side1":{other}}}).distance/millimeter]);
 }}'''
open('work/prep/test.fs','w').write(s.split('if(definition.nod')[0]+q+'\n},'+s.split('}, {"aperture"')[-1].join([' {"aperture"','']))
