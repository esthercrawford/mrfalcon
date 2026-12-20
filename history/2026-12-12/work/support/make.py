from pathlib import Path
import json
d=Path('work/support')
s=json.load(open(d/'input.json'))['result']['content'][0]['text'].strip()
s=s.replace('FalconOptics','FalconCradle').replace('falconOptics','falconCradle')
s=s.replace('precondition {','''precondition {
 annotation {"Name":"Spring OD envelope"}
 isLength(definition.springDiameter,{(millimeter):[5,6,6.4]} as LengthBoundSpec);
 annotation {"Name":"Anchor height"}
 isLength(definition.anchor,{(millimeter):[94,96,98]} as LengthBoundSpec);''').replace('}, {"lightPilot"', '}, {"anchor":96*millimeter,"springDiameter":6*millimeter,"lightPilot"')
q='''
const hz=definition.anchor/millimeter;
const axX=vector(1,0,0);
const sr=definition.springDiameter/millimeter;
const heightDiff=185-hz;
const armRadius=32;
const upperZ=185-armRadius;
const postX=8.8;
const originalPitch=evVolume(context,{"entities":v218})/millimeter^3;
const originalYaw=evVolume(context,{"entities":v150})/millimeter^3;
const leg=boxF(context,id+"leg",vector(9.25,-35,162.5),vector(16.5,9,29),0,axX);
const shoe=boxF(context,id+"shoe",vector(9.25,-27.75,hz-1),vector(16.5,23.5,12),0,axX);
var springPins=[];
var springSleeves=[];
for(var ixSpring=0;ixSpring<2;ixSpring+=1){
 const supportId=id+("end"~ixSpring);
 const isUpper=ixSpring==1;
 const pivotZ=isUpper?upperZ:hz;
 const forkSolid=isUpper?leg:shoe;
 const openEnd=boxF(context,supportId+"bay",vector(postX,-35,pivotZ+(isUpper?-1:1)),vector(7.6,12,14),0,axX);
 const shaftCut=rod(context,supportId+"clear",vector(3,-35,pivotZ),3.5,7,axX);
 const farTap=rod(context,supportId+"tap",vector(15,-35,pivotZ),pilot,8,axX);
 subF(context,supportId+"carve",forkSolid,[openEnd,shaftCut,farTap]);
 const pinHead=rod(context,supportId+"cap",vector(-0.5,-35,pivotZ),5.6,3,axX);
 const pinStem=rod(context,supportId+"stem",vector(6.8,-35,pivotZ),3,11.6,axX);
 const pinThread=rod(context,supportId+"thread",vector(14.8,-35,pivotZ),2.4,4.4,axX);
 const pinPart=joinF(context,supportId+"bolt",[pinHead,pinStem,pinThread]);
 const tube=rod(context,supportId+"tube",vector(postX,-35,pivotZ),4,7,axX);
 const tubeBore=rod(context,supportId+"bore",vector(postX,-35,pivotZ),3.2,10,axX);
 subF(context,supportId+"drill",tube,[tubeBore]);
 setProperty(context,{"entities":pinPart,"propertyType":PropertyType.NAME,"value":"REF M3x16 pivot "~ixSpring});
 setProperty(context,{"entities":tube,"propertyType":PropertyType.NAME,"value":"REF 4 x 3.2 x 7 sleeve "~ixSpring});
 setProperty(context,{"entities":pinPart,"propertyType":PropertyType.APPEARANCE,"value":color(0.44,0.51,0.55)});
 setProperty(context,{"entities":tube,"propertyType":PropertyType.APPEARANCE,"value":color(0.74,0.58,0.26)});
 springPins=append(springPins,pinPart);
 springSleeves=append(springSleeves,tube);
}
const newLow=qUnion([shoe,springPins[0],springSleeves[0]]);
const newHigh=qUnion([leg,springPins[1],springSleeves[1]]);
println(["low to body",evDistance(context,{"side0":newLow,"side1":fixedSkin}).distance/millimeter]);
println(["top pinch gap",evDistance(context,{"side0":newHigh,"side1":qUnion([v825,v828])}).distance/millimeter]);
println(["bottom pinch gap",evDistance(context,{"side0":newLow,"side1":v822}).distance/millimeter]);
joinF(context,id+"appendLeg",[v218,leg]);
joinF(context,id+"appendShoe",[v150,shoe]);
if(evaluateQueryCount(context,v218)!=1 || evaluateQueryCount(context,v150)!=1) throw regenError("Check spring supports");
println(["delta",evVolume(context,{"entities":v218})/millimeter^3-originalPitch,evVolume(context,{"entities":v150})/millimeter^3-originalYaw]);
for(var np in [v218,v150,springPins[1],springSleeves[1]]){
 println(["support",evVolume(context,{"entities":np})/millimeter^3,evApproximateCentroid(context,{"entities":np})/millimeter]);
}
const lowerAssembly=qUnion([springPins[0],springSleeves[0],v150]);
const upperAssembly=qUnion([springPins[1],springSleeves[1],v218]);
const springTop=vector(postX,-35+armRadius*sin(definition.nod),185-armRadius*cos(definition.nod));
const springBase=vector(postX,-35,hz);
const springAxis=normalize(springTop-springBase);
const springSpan=norm(springTop-springBase);
const springBody=rod(context,id+"springBody",(springTop+springBase)/2,sr,springSpan-5,springAxis);
var springEyes=[];
for(var ei=0;ei<2;ei+=1){
 const eyeCenter=ei==0?springBase:springTop;
 const eyeOuter=rod(context,id+("eyeO"~ei),eyeCenter,5.8,0.7,axX);
 const eyeBore=rod(context,id+("eyeI"~ei),eyeCenter,4.4,3,axX);
 subF(context,id+("openEye"~ei),eyeOuter,[eyeBore]);
 springEyes=append(springEyes,eyeOuter);
}
const springRef=joinF(context,id+"springRef",[springBody,springEyes[0],springEyes[1]]);
setProperty(context,{"entities":springRef,"propertyType":PropertyType.NAME,"value":"REF spring clearance and eyes"});
setProperty(context,{"entities":springRef,"propertyType":PropertyType.APPEARANCE,"value":color(0.92,0.54,0.13)});
println(["span",springSpan]);
'''
s=s.replace('const headSet=qUnion([','const headSet=qUnion([springPins[1],springSleeves[1],').replace('const yokeSet=qUnion([','const yokeSet=qUnion([springPins[0],springSleeves[0],springRef,')
i=s.index('const headSet=')
j=s.index('const fixedSkin=')
k=s.index('const headSkin=')
s=s[:i]+s[j:k]+q+s[i:j]+s[k:]
s=s.replace('const parts=qBodyType','''println(["eye walls",evDistance(context,{"side0":springRef,"side1":qUnion([v218,v150])}).distance/millimeter]);
println(["sleeve eyes",evDistance(context,{"side0":springRef,"side1":qUnion(springSleeves)}).distance/millimeter]);
println(["shell",evDistance(context,{"side0":qUnion([lowerAssembly,upperAssembly,springRef]),"side1":headSkin}).distance/millimeter]);
const parts=qBodyType''')
(d/'study.fs').write_text(s)
(d/'test.fs').write_text(s)
