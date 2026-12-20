from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
out='../Falcon-A1-review-only.zip'
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for f in sorted(Path('.').rglob('*')):
  if not f.is_file() or any(i in f.parts for i in ['.pio','__pycache__']):continue
  if f.name in ['path.dylib','pack0.py','route0.py','run.log','bundle.py','routing.log'] or f.suffix=='.kicad_prl':continue
  z.write(f,'Falcon-A1/'+str(f))
with ZipFile(out) as z:
 assert not z.testzip()
 print(len(z.namelist()),Path(out).stat().st_size)
