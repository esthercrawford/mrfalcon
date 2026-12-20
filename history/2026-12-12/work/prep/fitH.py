from pathlib import Path
d=Path("work/prep")
s=(d/'H.fs').read_text()
q='''const eyeL=qUnion([v608,v611,v624,v627,v634,v637,v644]);
const eyeR=qUnion([v693,v696,v709,v712,v719,v722,v729]);
const eyePair=qUnion([eyeL,eyeR]);
println(evDistance(context,{"side0":eyeL,"side1":eyeR}).distance/millimeter);
for(var hit in evCollision(context,{"tools":eyePair,"targets":v686})) { println(hit.type); }
for(var hit in evCollision(context,{"tools":qUnion([v608,v693]),"targets":qUnion([v624,v627,v634,v637,v644,v709,v712,v719,v722,v729])})) { println(hit.type); }
println("crown");
for(var hit in evCollision(context,{"tools":v686,"targets":qUnion([v252,v255,v258])})) { println(hit.type); }
'''
(d/'test.fs').write_text(s.split('if(definition.nod')[0]+q+'\n}, {"setback"'+s.split('}, {"setback"')[-1])
