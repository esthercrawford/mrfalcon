from pathlib import Path
import re,sys
d=Path("work/prep")
s=(d/"live.fs").read_text().replace("FalconG","FalconH").replace("falconG","falconH")
dy=float(sys.argv[1])
s=s.replace('precondition {','''precondition {
 annotation {"Name":"Head setback"}
 isLength(definition.setback,{(millimeter):[0,%s,9]} as LengthBoundSpec);'''%dy).replace('{"aperture":21.6','{"setback":%s*millimeter,"aperture":21.6'%dy).replace('const wall=', 'const aft=definition.setback/millimeter;\n const wall=')
for n in [483,490,491,492,493]:
 s=re.sub('(const v%d=.*?)-29.0,'%n,r'\g<1>-29.0-aft,',s)
s=s.replace('v489",vector(0.0,0.0,105.0)','v489",vector(0.0,-aft,105.0)')
s=s.replace('const pivot=', '''opTransform(context,id+"balance",{"bodies":headSkin,"transform":transform(vector(0,aft,0)*millimeter)});
const pivot=''')
s=s.replace('vector(38.0,18.0,30.0),3','vector(34.0,13.0,30.0),3')
s=s.replace('const v217=subF', '''const web=boxF(context,id+"web",vector(0,-6,206),25,0,vector(1,0,0));
 const v217=subF'''.replace('25,0,vector(1,0,0)','vector(24,20,12),3,vector(0,1,0)')).replace('[v208,v209','[web,v208,v209')
s=s.replace('const v483=boxF','const v483=boxF')
(d/'H.fs').write_text(s)
q=(d/'study.py').read_text().replace('live.fs','H.fs').replace("s.split('}, {\"aperture\"')","s.split('}, {\"setback\"')").replace("[' {\"aperture\"'","[' {\"setback\"'")
(d/'studyH.py').write_text(q)
