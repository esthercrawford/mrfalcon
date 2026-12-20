from pathlib import Path
d=Path('work/drive')
s=(d/'drive.fs').read_text()
q='''
const yd=qUnion([v78,v81,v84,v89,v94,v126,v129,v224,v239,v261,v264,v267,v270]);
const pd=qUnion([v100,v106,v114,v122,v161,v195,v198,v199,v202,v205,v218,v233,v248,lowerAssembly,upperAssembly]);
const mAvoid=qUnion([v27,fixedSkin,v89,v45,v129,v84,v261,v264,v267,v270]);
const pAvoid=qUnion([headSkin,v161,v114,v199,v106,v205,v206,v218,v825,v828,upperAssembly,springRef]);
for(var b=0;b<4;b+=1){
 const driverId=id+("testDrive"~b);
 const dx=[0,-reach,reach,0][b];
 const dy=[-reach,0,0,reach][b];
 const yy=37.83678151+dy;
 const ydrv=rod(context,driverId+"ya",vector(dx,yy,96.2),3,100,vector(0,0,1));
 const pdrv=rod(context,driverId+"pa",vector(79.2,yy-35,185-dx),3,100,vector(1,0,0));
 println(["tool",b,evDistance(context,{"side0":ydrv,"side1":yd}).distance/millimeter,evDistance(context,{"side0":pdrv,"side1":pd}).distance/millimeter]);
}
const pitchPair=qUnion([v100,v122,v290,v298,v306,v314]);
const yawPair=qUnion([v81,v94,v286,v294,v302,v310]);
var lastDelta=0;
var st=0;
for(var delta in [-1,-0.5,0,0.5,1]){
 const motId=id+("mot"~st);
 opTransform(context,motId+"translate",{"bodies":qUnion([pitchPair,yawPair]),"transform":transform(vector(0,delta-lastDelta,0)*millimeter)});
 println(["end",delta,evDistance(context,{"side0":v81,"side1":mAvoid}).distance/millimeter,evDistance(context,{"side0":v100,"side1":pAvoid}).distance/millimeter,evDistance(context,{"side0":v94,"side1":v78}).distance/millimeter,evDistance(context,{"side0":v122,"side1":v195}).distance/millimeter]);
 lastDelta=delta;
 st+=1;
}
opTransform(context,id+"rezero",{"bodies":qUnion([pitchPair,yawPair]),"transform":transform(vector(0,-1,0)*millimeter)});
var oldTilt=0;
var stepN=0;
for(var angleN in [-13.74,-12,-8,-4,0,4,8,12,13.74]){
 opTransform(context,id+("nodTest"~stepN),{"bodies":headSet,"transform":rotationAround(pivot,(angleN-oldTilt)*degree)});
 println(["arc",angleN,evDistance(context,{"side0":pitchPair,"side1":headSet}).distance/millimeter]);
 stepN+=1;
 oldTilt=angleN;
}
'''
(d/'trace.fs').write_text(s.split('const parts=qBodyType')[0]+q+'\n}, {"gaugeOnly"'+s.split('}, {"gaugeOnly"')[-1])
