from pathlib import Path
d=Path('work/light');s=(d/'study.fs').read_text()
q=Path('work/route/checkfinal.py').read_text().split("'''")[1]
q=q.replace('println(["fork"','println(["fork"')
q+='''
opTransform(context,id+"lookUp",{"bodies":headSkin,"transform":rotationAround(pivot,-16*degree)});
const source=vector(0,-35,185)+vector(0,-53.95*cos(8*degree)-60.5*sin(8*degree),53.95*sin(8*degree)-60.5*cos(8*degree));
const obstacles=qUnion([qSubtraction(headSkin,qUnion([module,glass])),yokeSet,fixedSkin]);
var testCount=0;
for(var targetPoint in [vector(0,-245,0),vector(-74,-140,0),vector(74,-140,0),vector(-74,-350,0),vector(74,-350,0)]){
 const ray=targetPoint-source;
 const pathTool=rod(context,id+("sight"~testCount),source+ray/2,0.2,norm(ray),normalize(ray));
 println(["sight",testCount,evDistance(context,{"side0":obstacles,"side1":pathTool}).distance/millimeter]);
 testCount+=1;
}
'''
(d/'test.fs').write_text(s.split('if(definition.nod')[0]+q+'\n}, {"lightPilot"'+s.split('}, {"lightPilot"')[-1])
