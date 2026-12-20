from pathlib import Path
d=Path('work/support');s=(d/'cradle.fs').read_text()
v=s[s.index('const springTop='):s.index('const springRef=')].replace('definition.nod','rotN').replace('id+','ip+')
q='''
const still=qUnion([fixedSkin,v27,v45,v78]);
const pivotHardware=qUnion([v218,v825,v828,springPins[1],springSleeves[1],followers[1]]);
const lowParts=qUnion([lowerAssembly,followers[0]]);
for(var it=0;it<2;it+=1){
 const toolPin=rod(context,id+("drv"~it),vector(-52,it==1?highY:lowY,it==1?upperZ:hz),5,100,axX);
 println(["tool",it,evDistance(context,{"side0":toolPin,"side1":qUnion([v161,v195,v150,v218,v822,v825,v828,v45,v78,v27])}).distance/millimeter,evDistance(context,{"side0":toolPin,"side1":qUnion([fixedSkin,headSkin])}).distance/millimeter]);
}
const pinchBit=rod(context,id+"pinchBit",vector(9,-43,122),5,100,vector(0,0,1));
println(["pinchBit",evDistance(context,{"side0":pinchBit,"side1":qUnion([v218,lowerAssembly,upperAssembly,springRef])}).distance/millimeter]);
var lastN=0;
var indexN=0;
for(var nd in [-13.74,-12,-10,-8,-6,-4,-2,0,2,4,6,8,10,12,13.74]){
 const ip=id+("sample"~indexN);
 const rotN=nd*degree;
 opTransform(context,ip+"spin",{"bodies":headSet,"transform":rotationAround(pivot,(nd-lastN)*degree)});
'''+v+'''
 const trialSpring=qUnion([springBody,hookStem,springEyes[0],springEyes[1]]);
 println(["nod",nd,springSpan,evDistance(context,{"side0":trialSpring,"side1":qUnion([v150,v218,v161,v195,headSkin])}).distance/millimeter,evDistance(context,{"side0":headSkin,"side1":qUnion([pivotHardware,lowParts])}).distance/millimeter,evDistance(context,{"side0":pivotHardware,"side1":qSubtraction(yokeSet,qUnion([springRef,v206]))}).distance/millimeter,evDistance(context,{"side0":trialSpring,"side1":qUnion(followers)}).distance/millimeter]);
 lastN=nd;
 indexN+=1;
}
var lastY=0;
var iy=0;
for(var yn in [-20.1,-15,-10,-5,0,5,10,15,20.1]){
 opTransform(context,id+("swing"~iy),{"bodies":lowParts,"transform":rotationAround(turn,(yn-lastY)*degree)});
 println(["yaw",yn,evDistance(context,{"side0":lowParts,"side1":still}).distance/millimeter]);
 lastY=yn;
 iy+=1;
}
'''
# isolate foreground spring names from parent scope
for k in ['springTop','springAxis','springBase','springSpan','springBody','hookStem','springEyes']:
 q=q.replace(k,'test'+k)
(d/'test.fs').write_text(s.split('const parts=qBodyType')[0]+q+'\n}, {"anchor"'+s.split('}, {"anchor"')[-1])
