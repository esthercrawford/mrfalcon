from pathlib import Path
x=Path('../../route/trans.py').read_text()
x=x.replace("Path('work/route')","Path('I')").replace("Path('work/prep/H.fs')","Path('I/source.fs')")
x=x.replace(" key,fn,arg=m.groups()",""" key,fn,arg=m.groups()
  if key=='v778':
   E[key]=cq.Workplane('XY').sphere(1).val().transformGeometry(cq.Matrix([[31,0,0,0],[0,15,0,0],[0,0,4,0]]))
   continue""")
x=x.replace("q.exportBrep", "q.exportBrep")
Path('I/trans.py').write_text(x)
