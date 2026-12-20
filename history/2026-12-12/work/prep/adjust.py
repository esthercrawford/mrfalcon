import re
from pathlib import Path
d=Path('work/prep')
s=(d/'H.fs').read_text()
for n in [576,580,584,588,661,665,669,673,*range(612,645),*range(697,730)]:
 s=re.sub('(const v%d=.*?,-76.0,)194.0'%n,r'\g<1>201.5',s)
s=s.replace('17.65,3.6,0.0),vector(1.9,0.8,4.0)','15.7,3.6,0.0),vector(1.6,0.8,3.0)').replace('vector(33.0,2.6,10.0)','vector(29.4,2.6,10.0)')
(d/'H.fs').write_text(s)
