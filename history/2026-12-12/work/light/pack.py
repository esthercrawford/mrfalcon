import json, csv, zipfile, re, hashlib
from pathlib import Path
import xml.etree.ElementTree as ET
p=Path('outputs/Falcon-Prep')
d=Path('work/light')
for n,s in [('readI',Path('work/route/final.fs')),('get_featurescript',d/'study.fs')]:
 a=json.loads((d/(n+'.json')).read_text())['result']['content'][0]['text'].strip()
 assert a==s.read_text().strip()
 print('verified',n)
for f in p.rglob('*.svg'): ET.parse(f)
for f in p.rglob('*'):
 if f.suffix not in ['.md','.html']:continue
 for i in re.findall(r'\]\(([^)#]+)' if f.suffix=='.md' else r'href="([^"#]+)',f.read_text()):
  if not i.startswith('http'): assert (f.parent/i).exists(),(f,i)
assert len(list(csv.reader((p/'build/Toolpaths.csv').open())))==146
z=p.with_suffix('.zip')
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED) as a:
 for f in sorted(p.rglob('*')):
  if f.is_file() and all(not n.startswith('.') and n!='__pycache__' for n in f.parts):
   assert not f.name.endswith('.gcode')
   a.write(f,f.relative_to(p.parent))
with zipfile.ZipFile(z) as a:
 assert a.testzip() is None
 print(len(a.namelist()),'files verified',z.stat().st_size)
