from pathlib import Path
import json,math,re
d=Path('work/drive')
s=json.load(open(d/'input.json'))['result']['content'][0]['text'].strip()
s=s.replace('FalconCradle','FalconDrive').replace('falconCradle','falconDrive')
s=s.replace('precondition {','''precondition {
 annotation {"Name":"Drive gauge only"}
 definition.gaugeOnly is boolean;
 annotation {"Name":"Motor mounting square"}
 isLength(definition.mountSquare,{(millimeter):[15,15.5,16]} as LengthBoundSpec);
 annotation {"Name":"Motor boss slot width"}
 isLength(definition.bossWidth,{(millimeter):[13,14.4,15]} as LengthBoundSpec);''').replace('}, {"anchor"', '}, {"gaugeOnly":false,"mountSquare":15.5*millimeter,"bossWidth":14.4*millimeter,"anchor"')
coords=[('0','-reach'),('-reach','0'),('reach','0'),('0','reach')]
def mod(m):
 k=int(m[1]);l=m[0]
 if k in [48,172]:return l.replace('vector(14.0,2.0','vector(bossWidth,2.0')
 if k in [49,50,173,174]:return l.replace('),14,12,','),bossWidth,12,')
 if 51<=k<=66 or 175<=k<=190:
  base=k-51 if k<=66 else k-175
  if base%4==3:return l
  x,y=coords[base//4];extra=['','-1','+1'][base%4]
  return re.sub(r'vector\(-?7.75,[\d.]+,45.0\)',f'vector({x},37.83678151+({y}){extra},45.0)',l)
 if k in [286,287,294,295,302,303,310,311]:
  x,y=coords[(k-286)//8];return re.sub(r'vector\(-?7.75,[\d.]+,45.3\)',f'vector({x},37.83678151+({y}),45.3)',l)
 if k in [79,95]:return l+f'\n moveF(context,id+"clock{k}",v{k},rotationAround(line(vector(0,37.83678151,0)*millimeter,vector(0,0,1)),45*degree));'
 return l
s=re.sub(r'const v(\d+)=.*?;',mod,s)
block=s[s.index(' const v46='):s.index(' const v69=')]
block=block.replace('0.0,13.0,44.5','0.0,22.0,44.5').replace('80.0,88.0,5.0),10','42.0,74.0,5.0),4').replace('v','v')
block=block.replace(' const v46',' const v46')
insert='''
 const reach=definition.mountSquare/(sqrt(2)*millimeter);
 const bossWidth=definition.bossWidth/millimeter;
 if(definition.gaugeOnly){
'''+block+'''
 moveF(context,id+"toBed",v68,transform(vector(0,0,-42)*millimeter));
 setProperty(context,{"entities":v68,"propertyType":PropertyType.NAME,"value":"04 Drive fit gauge PETG"});
 setProperty(context,{"entities":v68,"propertyType":PropertyType.APPEARANCE,"value":color(0.18,0.34,0.43)});
 println(["gauge",evVolume(context,{"entities":v68})/millimeter^3]);
 return;
 }
'''
# Distinct names for gauge bodies.
insert=re.sub(r'\bv(\d+)\b',r'gPart\1',insert)
s=s.replace(' const v1=boxF',insert+' const v1=boxF')
s=s.replace('const parts=qBodyType','''println(["drive volumes",evVolume(context,{"entities":v78})/millimeter^3,evVolume(context,{"entities":v195})/millimeter^3]);
const parts=qBodyType''')
(d/'drive.fs').write_text(s)
(d/'test.fs').write_text(s)
(d/'gauge.fs').write_text(s.replace('"gaugeOnly":false','"gaugeOnly":true'))
