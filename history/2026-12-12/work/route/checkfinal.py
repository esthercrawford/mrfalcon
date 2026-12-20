from pathlib import Path
d=Path('work/route');s=(d/'final.fs').read_text()
q='''const pitchDrive=qUnion([v114,v199,v202,v205,v218,v825,v828]);
println(["drive",evDistance(context,{"side0":headSkin,"side1":pitchDrive}).distance/millimeter]);
for(var ii=0;ii<=8;ii+=1){
 opTransform(context,id+("hp"~ii),{"bodies":headSkin,"transform":rotationAround(pivot,(ii==0?-8:2)*degree)});
 println(["fork",-8+ii*2,evDistance(context,{"side0":headSkin,"side1":yokeSet}).distance/millimeter]);
 for(var jj=0;jj<=10;jj+=1){
 opTransform(context,id+("spin"~ii~"q"~jj),{"bodies":fixedSkin,"transform":rotationAround(turn,(jj==0?-15:3)*degree)});
 println(["body",-8+ii*2,15-3*jj,evDistance(context,{"side0":headSkin,"side1":fixedSkin}).distance/millimeter]);}
 opTransform(context,id+("zero"~ii),{"bodies":fixedSkin,"transform":rotationAround(turn,-15*degree)});
}
'''
(d/'test.fs').write_text(s.split('if(definition.nod')[0]+q+'\n}, {"showRoute"'+s.split('}, {"showRoute"')[-1])
