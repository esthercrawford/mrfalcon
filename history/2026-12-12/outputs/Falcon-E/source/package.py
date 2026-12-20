import json,zipfile,csv
from xml.sax.saxutils import escape
from xml.etree import ElementTree as ET
items=json.load(open('model.json'))
file='../Falcon-E-Review.3mf'
with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as z,open('../Parts.csv','w') as f:
 w=csv.writer(f);w.writerow(['Part','Group','Motion','Geometry'])
 z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
 with z.open('3D/3dmodel.model','w') as xml:
  def put(s):xml.write(s.encode())
  put('<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><metadata name="Title">Mr Falcon E - layout only</metadata><resources><basematerials id="1">')
  for i,(n,c,g,k,v,t) in enumerate(items):
   col=''.join('%02X'%round(x*255) for x in c)
   put(f'<base name="E{i}" displaycolor="#{col}"/>')
  put('</basematerials>')
  for i,(n,c,g,k,v,t) in enumerate(items):
   w.writerow([n,k,['Fixed','Turn','Nod + turn'][g],'envelope' if n.startswith('REF') else 'proposed'])
   put(f'<object id="{i+2}" name="{escape(n)}" type="model" pid="1" pindex="{i}"><mesh><vertices>')
   put(''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%tuple(p) for p in v))
   put('</vertices><triangles>')
   put(''.join('<triangle v1="%s" v2="%s" v3="%s"/>'%tuple(a) for a in t))
   put('</triangles></mesh></object>')
  put('<object id="999" type="model" name="Mr Falcon E"><components>'+''.join(f'<component objectid="{i+2}"/>' for i in range(len(items)))+'</components></object></resources><build><item objectid="999"/></build></model>')
with zipfile.ZipFile(file) as z:
 assert z.testzip()==None
 root=ET.fromstring(z.read('3D/3dmodel.model'))
 print(len(root.findall('.//{*}mesh')),len(items))
