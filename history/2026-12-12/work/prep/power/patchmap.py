from pathlib import Path
p=Path('../../../work/prep/power/map.py');s=p.read_text()
s=s.replace('H baseline','Revision I').replace('text(564,268','text(618,268')
s=s.replace('markerUnits="userSpaceOnUse"','markerUnits="userSpaceOnUse"').replace('orient="auto-start-reverse"','orient="auto"')
s=s.replace('def box(x,y','''for i,c in enumerate(colors):
 s.append(f'<defs><marker id="start{i}" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="1" refY="6" orient="auto"><path d="M 11 1 L 0 6 L 11 11 Z" fill="{c}"/></marker></defs>')
def box(x,y''').replace('marker-start="url(#tip','marker-start="url(#start')
s=s.replace('line([(520,184),(551,184),(551,517),(590,517)],0)','''line([(552,206),(552,517),(590,517)],0)
s.append('<circle cx="552" cy="206" r="4" fill="#a44232"/>')
for mark in [276,337]: s.append(f'<rect x="546" y="{mark-4}" width="12" height="8" fill="#e7edf0"/>')''')
p.write_text(s)
