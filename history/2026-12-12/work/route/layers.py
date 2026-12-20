import trimesh as t, numpy as np, shapely as g, json, csv
from pathlib import Path
d=Path('outputs/Falcon-Prep/build')
def svg(p):
 return ' '.join('M'+' '.join(f'{x:.3f},{-y:.3f}' for x,y in r.coords)+'Z' for geo in g.get_parts(p.simplify(.012)) for r in [geo.exterior,*geo.interiors])
result={};rows=[]
for n in ['01-PETG','02-PLA']:
 mesh=t.load(d/(n+'.stl'));assert mesh.is_volume
 slices=[];vol=0;islands=0;worst=0
 for i,z in enumerate(np.arange(.1,mesh.bounds[1,2],.2)):
  segs=t.intersections.mesh_plane(mesh,[0,0,1],[0,0,z])[:,:,:2].round(6)
  lines=g.multilinestrings(g.linestrings(segs))
  poly=g.build_area(lines)
  assert poly.is_valid and poly.area>0,(z,poly.area)
  residual=lines.length-poly.length
  assert abs(residual)<.01,(z,residual)
  vol+=poly.area*.2
  extra=poly.difference(previous.buffer(.2)) if i else g.Polygon()
  parts=list(g.get_parts(poly))
  fresh=sum(1 for p in parts if not p.intersects(previous)) if i else 0
  islands+=fresh;worst=max(worst,extra.area)
  slices.append([svg(poly),svg(extra),len(parts),round(extra.area,2),fresh])
  rows.append([n,i+1,round(z,2),len(parts),round(poly.area,2),round(extra.area,2),fresh])
  previous=poly
 print(n,len(slices),islands,round(worst,2),vol,mesh.volume,flush=True)
 result[n]=slices
with open(d/'layers.csv','w') as f:
 w=csv.writer(f);w.writerow(['Plate','Layer','Z midplane mm','Regions','Area mm2','New area outside 0.2 mm support offset mm2','Detached new regions']);w.writerows(rows)
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Mr Falcon · section viewer</title>
<style>body{margin:35px auto;max-width:900px;padding:0 20px;color:#264359;background:#f8f5ee;font:16px/1.5 system-ui}h1{font:37px Georgia;margin:0}svg{border-radius:15px;background:#e2e8e8;width:100%}select,button{font:inherit;padding:6px;border:1px solid #aaa;border-radius:9px;background:white}input{width:100%}span{color:#a94125}aside{margin:14px 0}p{max-width:750px}label{font-weight:600}</style>
<h1>Mr Falcon · sample layers</h1><p>Cross sections at 0.20 mm intervals. <span>Orange</span> shows material extending more than 0.20 mm beyond the layer below. Check those bridges in the printer slicer. These sections omit toolpaths, infill and supports.</p>
<select id=plate aria-label=Plate><option>01-PETG</option><option>02-PLA</option></select> <button id=worst>Largest overhang</button>
<aside><label id=stat for=layer></label><input type=range min=1 value=1 id=layer></aside>
<svg viewBox="-4 -94 159 99" role=img aria-label="Plate cross section"><path id=bodyPath fill="#274b65" fill-rule=evenodd /><path id=extra fill="#ff733c" fill-rule=evenodd /></svg>
<p id=detail></p>
<script>const data=REPLACE;
const el=id=>document.getElementById(id),slider=el('layer'),select=el('plate');
function show(){
 const a=data[select.value];slider.max=a.length;const i=Number(slider.value),[p,q,count,over,fresh]=a[i-1];
 el('bodyPath').setAttribute('d',p);el('extra').setAttribute('d',q);
 el('stat').textContent='Layer '+i+' of '+a.length+'  /  midplane '+(i*.2-.1).toFixed(2)+' mm';
 el('detail').textContent=count+' separate regions · '+over+' mm² beyond offset · '+fresh+' new detached regions';
}
slider.oninput=show;select.onchange=()=>{slider.value=1;show()};el('worst').onclick=()=>{const a=data[select.value].map(x=>x[3]);slider.value=1+a.indexOf(Math.max(...a));show()};show()</script></html>"""
(d/'Layers.html').write_text(html.replace('REPLACE',json.dumps(result,separators=(',',':'))))
