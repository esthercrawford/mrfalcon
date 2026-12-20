from pathlib import Path
d=Path('work/route')
s=(d/'neutral.fs').read_text().replace('const v448=subF(context,id+"v448",v446,[v447]);','''const v837=subF(context,id+"v837",v446,[v447]);
 opPattern(context,id+"v838",{"entities":v837,"transforms":[transform(vector(0,0,0)*millimeter)],"instanceNames":["clone"]});
 const v838=qCreatedBy(id+"v838",EntityType.BODY);
 const v839=boxF(context,id+"v839",vector(0,161.8,100),vector(200,300,100),0,vector(0,0,1));
 const v840=boxF(context,id+"v840",vector(0,-137.8,100),vector(200,300,100),0,vector(0,0,1));
 const v448=subF(context,id+"v448",v837,[v839]);
 const v841=subF(context,id+"v841",v838,[v840]);
 if(evaluateQueryCount(context,v841)!=1) throw regenError("Check collar split");
 setProperty(context,{"entities":v841,"propertyType":PropertyType.NAME,"value":"Blue collar rear"});
 setProperty(context,{"entities":v841,"propertyType":PropertyType.APPEARANCE,"value":color(0.3176,0.4039,0.5451)});''').replace('v445,v443,v448,v449','v445,v443,v448,v841,v449').replace('"Blue collar"','"Blue collar front"').replace('vector(0.0,-58.0,86.0)','vector(0.0,-65.0,86.0)').replace('"Tag"','"REF Tag cap - loose"')
s=s.replace('const parts=qBodyType','''println(["collar seam mm",evDistance(context,{"side0":v448,"side1":v841}).distance/millimeter,"tag gap mm",evDistance(context,{"side0":v449,"side1":qUnion([v445,v448,v463,v478])}).distance/millimeter]);
const parts=qBodyType''')
(d/'final.fs').write_text(s)
(d/'test.fs').write_text(s)
