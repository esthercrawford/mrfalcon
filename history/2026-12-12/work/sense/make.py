from pathlib import Path
import json
s=Path('work/drive/drive.fs').read_text()
assert s.strip()==json.load(open('work/drive/get_featurescript.json'))['result']['content'][0]['text'].strip()
s=s.replace('FalconDrive','FalconSense').replace('falconDrive','falconSense')
s=s.replace('const parts=qBodyType', '''const oldParts=qUnion(evaluateQuery(context,qBodyType(qCreatedBy(id,EntityType.BODY),BodyType.SOLID)));
const yawPCB=boxF(context,id+"yawPCB",vector(0,0,21.5),vector(24,24,5),0,vector(0,0,1));
const pitchPCB=boxF(context,id+"pitchPCB",vector(-57.5,-35,185),vector(5,24,24),0,vector(1,0,0));
const yawMag=rod(context,id+"yawMag",vector(0,0,27),7,4,vector(0,0,1));
const pitchMag=rod(context,id+"pitchMag",vector(-52,-35,185),7,4,vector(1,0,0));
setProperty(context,{"entities":yawPCB,"propertyType":PropertyType.NAME,"value":"REF_Y_encoder_space_24x24x5"});
setProperty(context,{"entities":pitchPCB,"propertyType":PropertyType.NAME,"value":"REF_P_encoder_space_24x24x5"});
setProperty(context,{"entities":yawMag,"propertyType":PropertyType.NAME,"value":"REF_Y_magnet_space"});
setProperty(context,{"entities":pitchMag,"propertyType":PropertyType.NAME,"value":"REF_P_magnet_space"});
setProperty(context,{"entities":qUnion([yawPCB,pitchPCB]),"propertyType":PropertyType.APPEARANCE,"value":color(0.01,0.55,0.46)});
setProperty(context,{"entities":qUnion([yawMag,pitchMag]),"propertyType":PropertyType.APPEARANCE,"value":color(0.92,0.67,0.04)});
if(definition.yaw!=0*degree) opTransform(context,id+"senseyaw",{"bodies":qUnion([pitchPCB,pitchMag]),"transform":rotationAround(turn,definition.yaw)});
println(["boards",evDistance(context,{"side0":yawPCB,"side1":oldParts}).distance/millimeter,evDistance(context,{"side0":pitchPCB,"side1":oldParts}).distance/millimeter]);
println(["targets",evDistance(context,{"side0":yawMag,"side1":qSubtraction(oldParts,v126)}).distance/millimeter,evDistance(context,{"side0":pitchMag,"side1":qSubtraction(oldParts,v199)}).distance/millimeter]);
const parts=qBodyType''')
Path('work/sense/sense.fs').write_text(s)
s=s.replace('}, {"gaugeOnly":false', '''var prev=0;
var idxS=0;
for(var aS in [-13.74,-8,-4,0,4,8,13.74]){
 opTransform(context,id+("enc"~idxS),{"bodies":qUnion([headSet,pitchMag]),"transform":rotationAround(pivot,(aS-prev)*degree)});
 println(["sense",aS,evDistance(context,{"side0":pitchPCB,"side1":headSet}).distance/millimeter,evDistance(context,{"side0":pitchMag,"side1":qSubtraction(headSet,v199)}).distance/millimeter]);
 prev=aS;idxS+=1;
}
}, {"gaugeOnly":false''')
Path('work/drive/sense.fs').write_text(s)
