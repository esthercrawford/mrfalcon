from math import *
import json
base=open('work/e.fs').read().split(' const parts=')[0].replace('FalconDrive','FalconG').replace('falconDrive','falconG')
lib="""
function oval(context is Context,id is Id,rows is array,side is boolean,shrink is number) returns Query {
 var qs=[];
 var bodies=[];
 for(var i=0;i<size(rows);i+=1) {
  const v=rows[i];
  const ax=side?vector(1,0,0):vector(0,0,1);
  const org=side?vector(v[0],v[1],v[2]):vector(v[1],v[2],v[0]);
  const skId=id+("slice"~i);
  const sk=newSketchOnPlane(context,skId,{"sketchPlane":plane(org*millimeter,ax,side?vector(0,1,0):vector(1,0,0))});
  const big=v[3]>=v[4];
  skEllipse(sk,"e",{"center":vector(0,0)*millimeter,"majorAxis":big?vector(1,0):vector(0,1),"majorRadius":(max(v[3],v[4])-shrink)*millimeter,"minorRadius":(min(v[3],v[4])-shrink)*millimeter});
  skSolve(sk);
  qs=append(qs,qSketchRegion(skId));
  bodies=append(bodies,qCreatedBy(skId,EntityType.BODY));
 }
 opLoft(context,id+"form",{"profileSubqueries":qs,"bodyType":ToolBodyType.SOLID});
 opDeleteBodies(context,id+"clean",{"entities":qUnion(bodies)});
 return qCreatedBy(id+"form",EntityType.BODY);
}
"""
base=base.replace('annotation { "Feature Type Name"',lib+'annotation { "Feature Type Name"').replace('precondition {','''precondition {
 annotation {"Name":"Chest radial inset"}
 isLength(definition.wall,{(millimeter):[2,2.6,3.2]} as LengthBoundSpec);''').replace(' const seat=', ' const wall=definition.wall/millimeter;\n const seat=')
out=open('work/falcon.fs','w')
def emit(s):print(s,file=out)
emit(base.replace('221.6),2.5,12','224.0),2.5,16').replace('229.0),5.6','233.4),5.6'))
X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
src=open('work/buildfs.py').read()
exec(src[src.index('num=0'):src.index('count=0')])
num=400
def loft(rows,side=False,sh='0'):return op('oval',json.dumps(rows),str(side).lower(),sh)
def egg(x,y,z,a,b,d,e=1,lean=0,taper=0,floor=False):
 rows=[]
 for t in [-.9999,-.96,-.8,-.5,0,.5,.8,.96,.9999]:
  if floor and z+d*t<=0:continue
  rows.append(t)
 if floor:rows.insert(0,-z/d)
 def row(t):
  r=(1-abs(t)**(2/e))**(e/2)
  return [round(float(q),5) for q in (z+d*t,x,y+lean*t,a*r*(1+taper*t),b*r)]
 return loft([row(i) for i in rows])
def finish():
 emit('''const parts=qBodyType(qCreatedBy(id,EntityType.BODY),BodyType.SOLID);
 println(evaluateQueryCount(context,parts));
 println(evVolume(context,{"entities":parts})/millimeter^3);
}, {"seat":16.2*millimeter,"grip":5.05*millimeter,"pilot":2.6*millimeter,"wall":2.6*millimeter});''')
 out.close()
body=[[0,0,21,62.35,65],[6,0,22,69.875,72],[27,0,22,74.175,79],[49,0,18,73.1,78],[68,0,11,68.8,72],[89,0,4,60.2,60],[103,0,1,50.525,49],[116,0,0,45.15,43]]
inner=[[-2,0,21,59,62]]+body[1:]+[[120,0,0,45,43]]
chest=cut(loft(body),loft(inner,False,'wall'))
cream='F2E1CA';bone='FFF1DF'
names=[]
def part(name,v,col=cream):
 names.append(name)
 rgb=','.join(str(round(int(col[k:k+2],16)/255,4)) for k in (0,2,4))
 emit(f''' if(evaluateQueryCount(context,{v})!=1) throw regenError("Check {name}");
 setProperty(context,{{"entities":{v},"propertyType":PropertyType.NAME,"value":"{name}"}});
 setProperty(context,{{"entities":{v},"propertyType":PropertyType.APPEARANCE,"value":color({rgb})}});''')
 return v
def copy(q):
 global num
 num+=1
 emit(f''' opPattern(context,id+"v{num}",{{"entities":{q},"transforms":[transform(vector(0,0,0)*millimeter)],"instanceNames":["clone"]}});
 const v{num}=qCreatedBy(id+"v{num}",EntityType.BODY);''')
 return 'v'+str(num)
S=[-1,1]
def torso():return loft(body)
def skull():return egg(0,-23,187,77,71,68,.91,0,-.055)
def trim(v,tool):
 emit(f''' opBoolean(context,id+"trim{v}",{{"tools":qUnion([{v},{tool}]),"operationType":BooleanOperationType.INTERSECTION}});''')
 return "qCreatedBy(id+\"trim"+v+"\",EntityType.BODY)"
def split(v,y):
 rear=cut(copy(v),b(0,y-150.2,130,350,300,350))
 front=cut(v,b(0,y+150.2,130,350,300,350))
 return front,rear
# lower screw lands
pads=[]
for i in S:
 for y,end in [(-22,-62),(47,108)]:
  pads.append(trim(b(i*26,(y+end)/2,12.5,11,abs(end-y)+10,10),torso()))
chest=union(chest,*pads)
chest=cut(chest,*[c(i*26,y,12,2.6,16) for i in S for y in (-22,47)],b(0,97,13,20,36,11))
chest=cut(chest,*[c(i*5.3,-58,66-j*5.3+.008*(i*5.3)**2,2.64,23,Y) for j in range(3) for i in range(-3,4)])
front,rear=split(chest,12)
part('Chest - front',front);part('Chest - rear access',rear)
collar=cut(loft([[94,0,2,54,54],[96,0,2,57,57],[105,0,2,53,53],[108,0,2,50,50]]),torso())
part('Blue collar',collar,'51678B')
part('Tag',c(0,-58,86,27.6,6,Y),'752536')
part('Tail',cut(egg(-30,99,43,16,17,37,.94,11),torso()),bone)
for i in S:
 k='L ' if i<0 else 'R '
 hip=part(k+'Haunch',cut(egg(i*52,33,36,29,46,45,.88,6,floor=True),torso()))
 part(k+'Hind paw',cut(egg(i*57,-6,12,22,30,18,.81,floor=True),torso(),copy(hip)),bone)
 leg=part(k+'Foreleg',cut(loft([[z,i*x,y,a,d] for z,x,y,a,d in [(10,34,-56,14,14),(25,33,-54,17,16),(45,34,-45,17,18),(69,38,-34,20,19),(82,39,-28,17,16),(90,40,-25,8,8),(92,41,-23,.1,.1)]]),torso(),copy(hip)))
 part(k+'Paw',cut(egg(i*32,-64,12,24,24,20,.82,floor=True),torso(),copy(leg)),bone)
# head mounting
roof=trim(b(0,-29,242.6,38,18,30,3),skull())
shell=union(cut(skull(),egg(0,-23,187,74.8,68.8,65.8,.91,0,-.055)),roof)
shell=cut(shell,c(0,0,105,94,98),*[c(i*10,-29,240,3.6,34) for i in S],*[c(i*10,-29,249,8,34) for i in S],b(0,-92,148,48,55,28))
face,cap=split(shell,-11)
for i in S:
 for z in [170,207]:
  x=54*i
  face=union(face,trim(b(i*65,-18.2,z,34,14,11),skull()))
  face=cut(face,c(x,-17,z,2.6,16,Y))
  cap=union(cap,trim(b(i*65,-7.8,z,34,6,11),skull()))
  cap=cut(cap,c(x,-8,z,3.5,10,Y),c(x,36,z,8,81.6,Y))
  part('REF Rear M3x16 '+str(i)+' '+str(z),union(c(x,-12.8,z,2.5,16,Y),c(x,-3.4,z,5.6,2.8,Y)),'A1ABB7')
for i in S:
 for y in (-22,47):
  part('REF Tray M3x12 '+str(i)+' '+str(y),union(c(i*26,y,8.5,2.5,12),c(i*26,y,1.3,5.6,2.4)),'A1ABB7')
eyes=[]
for i in S:
 k='Left ' if i<0 else 'Right '
 def putEye(v):return to(turn(v,Z,i*20),i*27.9,-76,194)
 def plate(x,y,z,w,d,h,r=0):return putEye(b(i*x,y,z,w,d,h,r,'Y'))
 def axle(x,y,z,d,l):return putEye(c(i*x,y,z,d,l,Y))
 # integral seat against the curved skin, cropped to original external loft
 land=trim(plate(0,-9,3.75,50,18,49,8),skull())
 face=union(face,land)
 for j in S:
  face=union(face,axle(j*22.7,1.5,0,6.6,5))
  face=cut(face,axle(j*22.7,1.4,0,2.6,6.6))
 # 38 mm round board plus upper connection tab
 face=cut(face,axle(0,10,0,38.9,20),plate(0,10,19,26,20,16))
 # relief over glass, keep a narrow rim for edge support
 face=cut(face,axle(0,-1,0,35,3),c(i*30,-89,194,21.6,40,Y))
 board=union(axle(0,1.6,0,38,3.2),plate(0,1.6,18.25,25,3.2,16.5))
 part(k+'REF GC9A01 38 x 45.5',board,'181922')
 part(k+'REF header clearance',plate(0,8.3,23,22,10,7),'50606A')
 bar=cut(plate(0,5.5,0,52,3,7,2.5),plate(0,4,0,33,2.6,10),*[axle(j*22.7,5,0,3.5,6) for j in S])
 part(k+'removable LCD strap',bar,'263446')
 for j in S:
  part(k+'REF edge pad '+str(j),plate(j*17.65,3.6,0,1.9,.8,4),'978875')
  part(k+'REF LCD M3x8 '+str(j),union(axle(j*22.7,3,0,2.5,8),axle(j*22.7,8.4,0,5.6,2.8)),'A1ABB7')
 for name,x,z,diam,dep,rgb in [('iris',2.24,0,17.8,-.05,'8B5432'),('pupil',2.24,.45,12.8,-.11,'1D1514'),('glint',2.24-i*2.6,4.2,3.7,-.17,'FFF9EA')]:
  part(k+'pixels '+name,axle(x,dep,z,diam,.04),rgb)
part('Face - crown mount',face);part('Head - service cover',cap)
for i in S:
 k='L ' if i<0 else 'R '
 rows=[(147,91,-26,.3,.4),(150,92,-25,11,16),(159,93,-22,19,26),(174,91,-19,23,29),(189,85,-15,21,27),(208,75,-10,16,24),(220,64,-9,13,20),(224,57,-10,8,12),(225,54,-11,.3,.4)]
 ear=loft([[z+7,i*x,y-13,a,d] for z,x,y,a,d in rows])
 earIn=loft([[181+(z-174)*.93,i*x,y-13,a*.9,d*.92] for z,x,y,a,d in rows])
 part(k+'Ear',cut(ear,earIn,skull()),'AD8773')
 brow=loft([[i*x,y-13,z+7,a,d] for x,y,z,a,d in [(9,-76,207,.2,.2),(15,-76,213,4,4),(24,-72,215,7,6),(36,-67,212,9,6),(46,-60,205,9,5),(54,-54,199,6,3),(57,-51,198,.1,.1)]],True)
 part(k+'Brow',cut(brow,skull()),bone)
src=open('outputs/Falcon-E/source/forms.py').read()
for j,rows in enumerate(eval(src.split('for n,rows in enumerate(')[1].split('):')[0])):
 part('Tuft '+str(j),cut(loft([[x,y-13,z+7,a,d] for x,y,z,a,d in rows],True),skull()),bone)
def jaw(r):
 return union(egg(0,-83,153,57-r,32-r,29-r,.94),*[egg(i*21,-92,160,35-r,26-r,24-r,.96) for i in S])
part('Muzzle',cut(jaw(0),jaw(2.4),skull(),b(0,-94,125,50,20,22)),bone)
part('Nose',cut(egg(0,-117,172,13.8,9.5,10,.87,0,.22),*[egg(i*6,-125,169,2,2.4,2.3) for i in S]),'322320')
part('Mouth',loft([[140+7,0,-115,.3,.4],[153,0,-116,1,1],[161,0,-117,.82,1],[168,0,-118,.65,.5]]),'8B5B43')
part('REF Lens',to(turn(egg(0,0,0,31,15,4,.8),X,-34),0,-94,126),'FFE6A3')
print(len(names)+52)
finish()
