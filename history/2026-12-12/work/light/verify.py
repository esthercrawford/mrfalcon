from pathlib import Path
p=Path('work/light')
s=(p/'study.fs').read_text()
q='''
const refFixed=qUnion([fixedSkin,yokeSet]);
for(var chk in [[v772,v686],[bezel,plate],[plate,v772],[plate,module],[module,glass],[glass,bezel],[bolts,bezel],[bolts,plate],[bezel,v772]]){
 var list=[];
 for(var c in evCollision(context,{"tools":chk[0],"targets":chk[1]})){list=append(list,c.type);}
 println(["pair",list]);
}
const td=transform(vector(0,aft,0)*millimeter)*tc;
const tt=rotationAround(line(vector(0,0,0)*millimeter,vector(1,0,0)),-52*degree);
for(var j=0;j<2;j+=1){
 const tool=rod(context,id+("tool"~j),vector(20.4*(2*j-1),0,-51.8),5,100,lz);
 moveF(context,id+("toolmove"~j),tool,td);
 println(["driver",j,evDistance(context,{"side0":tool,"side1":qUnion([bezel,headSkin,qUnion([yokeSet,fixedSkin])])}).distance/millimeter]);
}
const wire=rod(context,id+"wire",vector(-10,-10,4.5),3.4,10,vector(0,1,0));
moveF(context,id+"moveWire",wire,td);
println(["exit",evDistance(context,{"side0":wire,"side1":headSkin}).distance/millimeter]);
const pull=qUnion([bezel,plate,glass,module]);
const rest=qUnion([qSubtraction(headSkin,cart),refFixed]);
var was=0;
for(var depth in [0,0.25,0.5,1,2,3,4,5,6,7,8,9,10,12,15,20,25,40,60,80,100]){
 if(depth>0)opTransform(context,id+("pull"~round(depth*100)),{"bodies":pull,"transform":transform(vector(0,-sin(52*degree),-cos(52*degree))*(depth-was)*millimeter)});
 println(["pull",depth,evDistance(context,{"side0":pull,"side1":rest}).distance/millimeter]);
 was=depth;
}
'''
q=q.replace('qUnion([bezel,headSkin,qUnion([yokeSet,fixedSkin])])','qUnion([qSubtraction(headSkin,bolts),refFixed])')
(p/'test.fs').write_text(s.split('const parts=qBodyType')[0]+q+'\n}, {"lightPilot"'+s.split('}, {"lightPilot"')[-1])
