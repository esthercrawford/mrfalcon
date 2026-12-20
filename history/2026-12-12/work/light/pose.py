from pathlib import Path
p=Path('work/light')
s=(p/'study.fs').read_text()
z=(p/'sweep.py').read_text().split('const source=')[1].split("'''")[0]
z='''opTransform(context,id+"raise",{"bodies":headSkin,"transform":rotationAround(pivot,-3*degree)});
const source='''+z.replace('8*degree','3*degree')+'''opTransform(context,id+"returnHead",{"bodies":headSkin,"transform":rotationAround(pivot,3*degree)});
'''+Path('work/route/offset.frag').read_text()
(p/'pose.fs').write_text(s.split('if(definition.nod')[0]+z+'\n}, {"lightPilot"'+s.split('}, {"lightPilot"')[-1])
