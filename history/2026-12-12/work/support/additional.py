from pathlib import Path
p=Path('work/support')
s=(p/'cradle.fs').read_text()
q='''
const fBody=qUnion([v445,v443,v448,v841,v449,v452,v455,v459,v463,v467,v470,v474,v478,v482]);
const exposed=qUnion([v27,v45,v78,v81,v100,v106,v114,v122,v126,v129,v132,v161,v195,v198,v199,v202,v205,v206,v233,v248,v285,v290,v293,v298,v301,v306,v309,v314,v822,v825,v828]);
for(var bi=0;bi<2;bi+=1){
 const bY=bi==0?lowY:highY;
 const bZ=bi==0?hz:upperZ;
 const corridor=rod(context,id+("corr"~bi),vector(-50.5,bY,bZ),6,103,axX);
 println(["head insertion",bi,evDistance(context,{"side0":corridor,"side1":exposed}).distance/millimeter]);
}
const originalPitchAssembly=qUnion([v114,v199,v202,v205,v218,v825,v828,v252,v255,v258,springPins[1],springSleeves[1],followers[1]]);
const forkPlate=qUnion([v161,v195,v150]);
for(var fi=0;fi<11;fi+=1) {
 const stepL=fi<4?1:10;
 opTransform(context,id+("front"~fi),{"bodies":v445,"transform":transform(vector(0,-stepL,0)*millimeter)});
 println(["collar off",fi,evDistance(context,{"side0":v445,"side1":qUnion([lowerAssembly,upperAssembly,springRef])}).distance/millimeter]);
}
'''+Path('work/route/offset.frag').read_text().replace('v252,yokeSet','v252,yokeSet,upperAssembly,followers[1]')
(p/'service.fs').write_text(s.split('const parts=qBodyType')[0]+q+'\n}, {"anchor"'+s.split('}, {"anchor"')[-1])
