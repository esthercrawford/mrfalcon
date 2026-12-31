"""Nod sensor N1 bench fixture. Local x forward, y up, z outward from inner cheek."""
from pathlib import Path
import json, numpy as np, manifold3d as md, trimesh as tr
M=md.Manifold
root=Path(__file__).resolve().parents[2]/'history/2026-12-12'
def box(x,y,z,w,h,d):
    return M.cube((w,h,d),True).translate((x,y,z))
def rod(x,y,z,r,h):
    return M.cylinder(h,r,r,64).translate((x,y,z))
def solid(t):
    a=M(md.Mesh(np.array(t.vertices,np.float32),np.array(t.faces,np.uint32)))
    assert a.status()==md.Error.NoError
    return a
def mesh(a):
    t=a.to_mesh()
    q=tr.Trimesh(t.vert_properties[:,:3],t.tri_verts)
    assert q.is_volume and q.body_count==1
    return q
neck=root/'outputs/Falcon-Prep/neck'
cheek=solid(tr.load(neck/'12-Idler.stl'))
cap=solid(tr.load(neck/'13-Cap.stl')).translate((0,52,6.4))
# Measure from the flat cheek outside the raised cap to outermost magnet face
reach=20.97
pad=0.5
gap=2
chip=1.7
pcb=1.6
tip=5+reach
back=tip+gap+chip+pcb
start=5+pad
end=back+5
# One piece, rear of bridge down. Four integral supports on component-free face.
part=box(-15.1,0,(11+end)/2,3.2,12,end-11)
part+=box(-18,0,13,12,15,4)+box(-22,0,(start+14)/2,6,15,14-start)
part+=box(-25,0,start+1.5,12,24,3)
part+=box(-.75,0,end-1.5,26.5,18,3)
part+=box(-14,0,end-1.5,5,12,3)
board=box(0,0,back-pcb/2,25.4,17.78,pcb)
hardware=M()
for x in (-10.16,10.16):
    for y in (-6.35,6.35):
        part+=rod(x,y,back,2.3,2.5)
        part-=rod(x,y,back-1,.85,8)
        board-=rod(x,y,back-2,1.25,3)
        hardware+=rod(x,y,back-pcb-2,2,2)
board+=box(0,0,back-pcb-chip/2,5,6,chip)
for x in (-10,10):
    board+=box(x,0,back-pcb-1.6,5.4,6,3.2)
plug=box(17,0,back-pcb-1.6,8.6,6,3.2)
axle=rod(0,0,-1,2.5,tip-2)+rod(0,0,tip-3,3.5,3)+rod(0,0,6.4,6,6)
def check(a,b):
    assert (a^b).volume()<1e-5
unit=part+board+hardware+plug
for obstacle in (cheek,cap,axle):
    check(unit,obstacle)
# Vary only the shaft reach, keeping the printed bracket fixed.
for delta in (-.5,0,.5):
    magnet=rod(0,0,tip+delta-3,3.5,3)
    distance=unit.min_gap(magnet,5)
    assert abs(distance-(gap-delta))<.001
    print("reach",reach+delta,"gap",round(distance,3))
for item in (hardware,board,plug):
    check(part,item)
for y in range(32):
    check(unit,cap.translate((1.1,y,0)))
print('fixture',part.bounding_box(),part.volume())
def to_world(obj):
    return obj.transform(np.array([[0.,0,-1,-25],[-1,0,0,-35],[0,1,0,185]]))
world=to_world(unit)
lead=to_world(box(23.8,0,back-pcb-1.6,5,5,2))
for k,n,c,i,v,f in json.loads((root/'work/prep/buildstudy/I/model.json').read_text()):
    if k not in ('v686','v553','v608','v624','v514','v528','v742','v644','v745','v772'):continue
    shell=solid(tr.Trimesh(v,f))
    distances=[]
    cable=[]
    for deg in range(-25,26):
        a=shell.translate((0,35,-185)).rotate((deg,0,0)).translate((0,-35,185))
        cable.append((a.min_gap(lead,5),deg,(a^lead).volume()))
        distances.append(a.min_gap(world,5))
    if min(cable)[0]<5: print('Straight lead',k,min(cable),max(v for _,_,v in cable))
    assert min(distances)>.6,(k,min(distances))
    print(k,n,round(min(distances),3),"mm (capped at 5)")
assert 0 < pad <= 1 and 18 < reach < 30
mesh(part.rotate((180,0,0)).translate((0,0,end))).export('N1-fit.stl')

assert tr.load('N1-fit.stl').is_volume
