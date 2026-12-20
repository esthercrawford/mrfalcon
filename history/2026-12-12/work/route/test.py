from pathlib import Path
import re,sys
d=Path('work/route')
s=(d/'I.fs').read_text()
m=sys.argv[1]
q=''
if m=='fit':
 for desc,a,b in [('seam','v445','v443'),('head','v553','v686'),('tray','v27','qUnion([v443,v445])'),('body-drive','qUnion([v443,v445])','qUnion([v45,v78,v81,v151,v261,v264,v267,v270,v273,v276,v279,v282])'),('stops','qUnion([v206,v151])','qUnion([v150,v218,v114,v94,v239,v224,v122,v89])'),('pinch','qUnion([v822,v825,v828])','qUnion([v161,v195,headSkin,v151,v206,v100,v199,v126])'),('trayHeads','qUnion([v559,v562,v565,v568])','v27')]:
  q+=f'println(["{desc}",evDistance(context,{{"side0":{a},"side1":{b}}}).distance/millimeter]);\nprintln(evCollision(context,{{"tools":{a},"targets":{b}}}));\n'
elif m=='mass':
 names=dict(re.findall(r'entities":(v\d+),"propertyType":PropertyType.NAME,"value":"([^"]+)"',s))
 for v in re.search('const headSet=qUnion\(\[(.*?)\]',s)[1].split(','):
  q+=f'println(["{names[v]}",evVolume(context,{{"entities":{v}}})/millimeter^3,evApproximateCentroid(context,{{"entities":{v}}})/millimeter]);\n'
elif m=='insert':
 q='''const train=qUnion([v27,v45,v78,v81,v151,v261,v264,v267,v270,v273,v276,v279,v282]);
 for(var ii=0;ii<10;ii+=1) {
 opTransform(context,id+("slide"~ii),{"bodies":v443,"transform":transform(vector(0,ii<3?2:8,0)*millimeter)});
 opTransform(context,id+("slideF"~ii),{"bodies":v445,"transform":transform(vector(0,ii<3?-2:-8,0)*millimeter)});
 println([ii,evDistance(context,{"side0":train,"side1":v443}).distance/millimeter,evDistance(context,{"side0":train,"side1":v445}).distance/millimeter]);
 }'''
elif m=='sweep':
 q=Path('work/route/sweepfrag').read_text()
else:q=(d/(m+'.frag')).read_text()
(d/'test.fs').write_text(s.replace('if(definition.nod',q+'\nif(definition.nod'))
