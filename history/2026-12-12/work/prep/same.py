from pathlib import Path
d=Path("work/prep")
s=(d/'H.fs').read_text()
t=Path("work/gstudy.fs").read_text()
q=t[t.index('const eyeL='):t.index('const pivot=')]
q+='''for(var hit in evCollision(context,{"tools":v686,"targets":qUnion([v252,v255,v258])})) { println(hit.type); }
'''
(d/'test.fs').write_text(s.replace('const pivot=',q+'const pivot='))
