import json,sys
from pathlib import Path
d=Path('work/route')
s=(d/'I.fs').read_text()
s=s.replace('precondition {','''precondition {
 annotation {"Name":"Neutral cable centerlines"}
 definition.showRoute is boolean;''').replace('}, {"setback"','}, {"showRoute":true,"setback"')
q='if(definition.showRoute && definition.yaw==0*degree && definition.nod==0*degree && definition.setback==6.95*millimeter){\n'
for n,(r,pts) in json.load(open(d/'better.json')).items():
 vecs=','.join('vector'+str(tuple(p))+'*millimeter' for p in pts)
 q+=' opFitSpline(context,id+"route'+n+'",{"points":['+vecs+']});\n'
 q+=' setProperty(context,{"entities":qCreatedBy(id+"route'+n+'",EntityType.BODY),"propertyType":PropertyType.NAME,"value":"REF '+n+' centerline D'+str(2*r)+'"});\n'
q+='}\n'
s=s.replace('const parts=qBodyType',q+'const parts=qBodyType')
(d/'neutral.fs').write_text(s)
(d/'test.fs').write_text(s)
