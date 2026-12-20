from pathlib import Path
s=Path('work/prep/live.fs').read_text()
s=s[:s.index('function oval')]
s+='''
annotation { "Feature Type Name" : "FalconEyeGauge" }
export const falconEyeGauge = defineFeature(function(context is Context,id is Id,definition is map)
precondition {
 annotation {"Name":"M3 pilot"} isLength(definition.pilot,{(millimeter):[2.4,2.6,2.8]} as LengthBoundSpec);
 annotation {"Name":"Board radial gap"} isLength(definition.gap,{(millimeter):[0.25,0.45,0.55]} as LengthBoundSpec);
}
{
 const z=vector(0,0,1);
 const seat=boxF(context,id+"seat",vector(0,3.75,4),vector(56,53.5,8),3,z);
 const dish=rod(context,id+"dish",vector(0,0,8),38+2*definition.gap/millimeter,8,z);
 const slot=boxF(context,id+"slot",vector(0,19,8),vector(26,16,8),0,z);
 const recess=rod(context,id+"recess",vector(0,0,4),35,5,z);
 const hole=rod(context,id+"hole",vector(2.24,0,2),21.6,8,z);
 const strap=boxF(context,id+"strap",vector(0,-31,1.5),vector(52,7,3),2.5,z);
 const notch=boxF(context,id+"notch",vector(0,-31,3),vector(33,10,2.6),0,z);
 var cuts=[dish,slot,recess,hole];
 var bores=[notch];
 for(var j=0;j<2;j+=1) {
  const x=(2*j-1)*22.7;
  cuts=append(cuts,rod(context,id+("pilot"~j),vector(x,0,5.4),definition.pilot/millimeter,6.6,z));
  bores=append(bores,rod(context,id+("clear"~j),vector(x,-31,2),3.5,8,z));
 }
 const face=subF(context,id+"pocket",seat,cuts);
 const bridge=subF(context,id+"bore",strap,bores);
 setProperty(context,{"entities":face,"propertyType":PropertyType.NAME,"value":"G display fit gauge - face up"});
 setProperty(context,{"entities":bridge,"propertyType":PropertyType.NAME,"value":"G strap - flip for assembly"});
 println([evVolume(context,{"entities":face})/millimeter^3,evVolume(context,{"entities":bridge})/millimeter^3]);
}, {"pilot":2.6*millimeter,"gap":0.45*millimeter});
'''
Path('work/prep/test.fs').write_text(s)
