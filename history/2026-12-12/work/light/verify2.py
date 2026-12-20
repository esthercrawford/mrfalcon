from pathlib import Path
p=Path('work/light')
s=(p/'study.fs').read_text()
q=''
for n,(a,b) in enumerate([['v772','v686'],['bezel','plate'],['plate','v772'],['plate','module'],['module','glass'],['glass','bezel'],['bolts','bezel'],['bolts','plate'],['bezel','v772']]):
 q+=f'println("pair{n}"); println(evCollision(context,{{"tools":{a},"targets":{b}}}));\n'
q+='''const fixedAll=qUnion([fixedSkin,yokeSet]);
const dTransform=transform(vector(0,aft,0)*millimeter)*tc;
for(var jj=0;jj<2;jj+=1){
 const bitTool=rod(context,id+("bit"~jj),vector(20.4*(2*jj-1),0,-51.8),5,100,lz);
 moveF(context,id+("bt"~jj),bitTool,dTransform);
 println(["driver",jj,evDistance(context,{"side0":bitTool,"side1":qUnion([qSubtraction(headSkin,bolts),fixedAll])}).distance/millimeter]);
}
const cableTest=rod(context,id+"cableTest",vector(-10,-10,4),3.4,10,vector(0,1,0));
moveF(context,id+"moveWire",cableTest,dTransform);
println(["exit",evDistance(context,{"side0":cableTest,"side1":headSkin}).distance/millimeter]);
const testPull=qUnion([bezel,plate,glass,module]);
const testRest=qUnion([qSubtraction(headSkin,cart),fixedAll]);
var lastDepth=0;
var idxDepth=0;
for(var dp in [0,0.25,0.5,1,2,3,4,5,6,7,8,9,10,12,15,20,25,40,60,80,100]){
 if(dp>0)opTransform(context,id+("pull"~idxDepth),{"bodies":testPull,"transform":transform(vector(0,-sin(52*degree),-cos(52*degree))*(dp-lastDepth)*millimeter)});
 println(["pull",dp,evDistance(context,{"side0":testPull,"side1":testRest}).distance/millimeter]);
 lastDepth=dp;
 idxDepth+=1;
}
'''
(p/'test.fs').write_text(s.split('const parts=qBodyType')[0]+q+'\n}, {"lightPilot"'+s.split('}, {"lightPilot"')[-1])
