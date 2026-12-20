from pathlib import Path
import json,sys
d=Path('work/light')
s=json.load(open(d/'get_featurescript.json'))['result']['content'][0]['text'].strip()
s=s.replace('FalconI','FalconOptics').replace('falconI','falconOptics')
s=s.replace('precondition {','''precondition {
 annotation {"Name":"Optics pilot diameter"}
 isLength(definition.lightPilot,{(millimeter):[2.45,2.6,2.75]} as LengthBoundSpec);
 annotation {"Name":"Optics cover side clearance"}
 isLength(definition.coverGap,{(millimeter):[0.20,0.30,0.40]} as LengthBoundSpec);''').replace('{"showRoute":true','{"lightPilot":2.6*millimeter,"coverGap":0.30*millimeter,"showRoute":false')
q='''
 // Removable optical test cartridge. Local Z points from the window to the heat spreader.
 const tc=transform(vector(0,-96.45,124.5)*millimeter)*rotationAround(line(vector(0,0,0)*millimeter,vector(1,0,0)),-52*degree);
 const lz=vector(0,0,1);
 const cg=definition.coverGap/millimeter;
 const rawBezel=boxF(context,id+"rawBezel",vector(0,0,2),vector(49,14,9),2,lz);
 const seatCut=boxF(context,id+"seatCut",vector(0,0,3),vector(32+2*cg,10+2*cg,9),0,lz);
 const winCut=boxF(context,id+"winCut",vector(0,0,-2),vector(29,8,4),0,lz);
 const leadCut=boxF(context,id+"leadCut",vector(-10,-6,5),vector(5,5,5),0,lz);
 const bezel=subF(context,id+"bezelCut",rawBezel,[seatCut,winCut,leadCut]);
 const glass=boxF(context,id+"glass",vector(0,0,0),vector(32,10,3),0,lz);
 const module=boxF(context,id+"module",vector(0,0,4),vector(28,9,5),0,lz);
 const plate=boxF(context,id+"plate",vector(0,0,7.25),vector(49,14,1.5),2,lz);
 const vol0=evVolume(context,{"entities":v772})/millimeter^3;
 var screws=[];
 for(var side=0;side<2;side+=1){
   const sign=2*side-1;
   const sx=sign*20.4;
   const lid=id+("socket"~side);
   const boss=rod(context,lid+"boss",vector(sx,0,11.25),7.6,6.5,lz);
   const web=boxF(context,lid+"web",vector(sign*24.5,1.8,10),vector(8,3.6,4),0,lz);
   const ear=joinF(context,lid+"ear",[boss,web]);
   const thread=rod(context,lid+"pilot",vector(sx,0,11.25),definition.lightPilot/millimeter,9,lz);
   subF(context,lid+"thread",ear,[thread]);
   moveF(context,lid+"place",ear,tc);
   joinF(context,lid+"add",[v772,ear]);
   const cb=rod(context,lid+"cb",vector(sx,0,-1.3),6.8,5,lz);
   const pass=rod(context,lid+"pass",vector(sx,0,3.5),3.6,9,lz);
   subF(context,lid+"outer",bezel,[cb,pass]);
   const thru=rod(context,lid+"thru",vector(sx,0,7.25),3.6,4,lz);
   subF(context,lid+"inner",plate,[thru]);
   const sh=rod(context,lid+"sh",vector(sx,0,7.2),3,12,lz);
   const cap=rod(context,lid+"cap",vector(sx,0,-0.3),5.6,3,lz);
   const bolt=joinF(context,lid+"bolt",[sh,cap]);
   setProperty(context,{"entities":bolt,"propertyType":PropertyType.NAME,"value":"REF M3x12 optic "~side});
   setProperty(context,{"entities":bolt,"propertyType":PropertyType.APPEARANCE,"value":color(0.43,0.45,0.47)});
   screws=append(screws,bolt);
 }
 const bolts=qUnion(screws);
 const cart=qUnion([bezel,glass,module,plate,bolts]);
 moveF(context,id+"cart",cart,tc);
'''
for var,name,rgb in [('bezel','Trial bezel PETG',(1,.945,.875)),('glass','REF 32x10x3 window',(.98,.8,.45)),('plate','REF 49x14x1.5 spreader',(.6,.64,.7)),('module','REF 28x9x5 optical stack limit',(.92,.55,.1))]:
 q+=' setProperty(context,{"entities":'+var+',"propertyType":PropertyType.NAME,"value":"'+name+'"});\n'
 q+=' setProperty(context,{"entities":'+var+',"propertyType":PropertyType.APPEARANCE,"value":color'+str(rgb)+'});\n'
q+='''
 if(evaluateQueryCount(context,v772)!=1) throw regenError("Check socket roots");
 println(["root change",evVolume(context,{"entities":v772})/millimeter^3-vol0]);
 for(var obj in [bezel,glass,module,plate,bolts]){
  println(["volume mm3",evVolume(context,{"entities":obj})/millimeter^3,"centroid",evApproximateCentroid(context,{"entities":obj})/millimeter]);
 }
'''
s=s[:s.index(' const v778=')]+q+s[s.index('\n',s.index('setProperty(context,{"entities":v780,"propertyType":PropertyType.APPEARANCE')):]
s=s.replace('v777,v780','v777,cart')
assert 'v780' not in s
s=s.replace('const parts=qBodyType','''println(["muzzle to face",evDistance(context,{"side0":v772,"side1":v686}).distance/millimeter]);
println(["bezel to muzzle",evDistance(context,{"side0":bezel,"side1":v772}).distance/millimeter]);
println(["light to face",evDistance(context,{"side0":cart,"side1":v686}).distance/millimeter]);
const parts=qBodyType''')
(d/'study.fs').write_text(s)
(d/'test.fs').write_text(s)
