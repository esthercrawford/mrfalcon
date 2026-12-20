p="work/falcon.fs"
s=open(p).read()
s=s.replace("precondition {",'''precondition {
 annotation {"Name":"Eye aperture diameter"}
 isLength(definition.aperture,{(millimeter):[20,21.6,22.5]} as LengthBoundSpec);
 annotation {"Name":"LCD side clearance"}
 isLength(definition.gap,{(millimeter):[0.25,0.45,0.55]} as LengthBoundSpec);''').replace('{"yaw":0*degree','{"aperture":21.6*millimeter,"gap":0.45*millimeter,"yaw":0*degree').replace('),21.6,40,vector', '),definition.aperture/millimeter,40,vector').replace('),38.9,20,vector','),38+2*definition.gap/millimeter,20,vector')
if 'trial' in s:
 s=s.replace('const pivot=', '''for(var hit in evCollision(context,{"tools":eyePair,"targets":v686})) { println(hit.type); }
 for(var hit in evCollision(context,{"tools":qUnion([v608,v693]),"targets":qUnion([v624,v627,v634,v637,v644,v709,v712,v719,v722,v729])})) { println(hit.type); }
 const pivot=''')
open(p,'w').write(s)
