from pathlib import Path
d=Path('work/support')
s=(d/'study.fs').read_text().replace('[5,6,6.4]','[4.8,5.2,5.4]').replace('"springDiameter":6*','"springDiameter":5.2*')
s=s.replace('var springPins=[];', 'var followers=[];\nvar springPins=[];')
s=s.replace(' springPins=append(springPins,pinPart);','''
 var ends=[];
 for(var sp=0;sp<2;sp+=1){
  const spacerId=supportId+("spacer"~sp);
  const centerSp=vector(postX+(2*sp-1)*2.3,-35,pivotZ);
  const blankSp=rod(context,spacerId+"blank",centerSp,6,3,axX);
  const innerSp=rod(context,spacerId+"inside",centerSp,4.2,5,axX);
  subF(context,spacerId+"hole",blankSp,[innerSp]);
  setProperty(context,{"entities":blankSp,"propertyType":PropertyType.NAME,"value":"REF 6 x 4.2 x 3 spacer "~ixSpring~" "~sp});
  setProperty(context,{"entities":blankSp,"propertyType":PropertyType.APPEARANCE,"value":color(0.73,0.77,0.79)});
  ends=append(ends,blankSp);
 }
 followers=append(followers,qUnion(ends));
 springPins=append(springPins,pinPart);''')
# Spacers with 3 mm OD radius between bodies would overlap a coil ending at 2.5. Use hook zones.
s=s.replace('const springBody=rod(context,id+"springBody",(springTop+springBase)/2,sr,springSpan-5,springAxis);','''const springBody=rod(context,id+"springBody",(springTop+springBase)/2,sr,springSpan-12,springAxis);
const hookStem=rod(context,id+"hookStem",(springTop+springBase)/2,0.7,springSpan-5,springAxis);''').replace('[springBody,springEyes','[springBody,hookStem,springEyes')
s=s.replace('const headSet=qUnion([springPins','const headSet=qUnion([followers[1],springPins').replace('const yokeSet=qUnion([springPins','const yokeSet=qUnion([followers[0],springPins')
s=s.replace('const parts=qBodyType','''println(["spacer eyes",evDistance(context,{"side0":springRef,"side1":qUnion(followers)}).distance/millimeter]);
const parts=qBodyType''')
(d/'cradle.fs').write_text(s);(d/'test.fs').write_text(s)
