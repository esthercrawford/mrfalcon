from pathlib import Path
d=Path('work/prep')
s=(d/'H.fs').read_text()
q='''const driveH=qUnion([v114,v199,v202,v205,v218]);
println(["drive",evDistance(context,{"side0":headSkin,"side1":driveH}).distance/millimeter]);
println(["bodies",evaluateQueryCount(context,qBodyType(qCreatedBy(id,EntityType.BODY),BodyType.SOLID))]);
for(var ii=0;ii<=11;ii+=1){
 opTransform(context,id+("p"~ii),{"bodies":headSkin,"transform":rotationAround(pivot,(ii==0?-10:2)*degree)});
 println(["yoke",-10+ii*2,evDistance(context,{"side0":headSkin,"side1":yokeSet}).distance/millimeter]);
 for(var jj=0;jj<=6;jj+=1){
 opTransform(context,id+("turn"~ii~"a"~jj),{"bodies":fixedSkin,"transform":rotationAround(turn,(jj==0?-15:5)*degree)});
 println(["skin",-10+ii*2,15-5*jj,evDistance(context,{"side0":headSkin,"side1":fixedSkin}).distance/millimeter]);}
 opTransform(context,id+("back"~ii),{"bodies":fixedSkin,"transform":rotationAround(turn,-15*degree)});
}
'''
(d/'test.fs').write_text(s.split('if(definition.nod')[0]+q+'\n}, {"setback"'+s.split('}, {"setback"')[-1])
