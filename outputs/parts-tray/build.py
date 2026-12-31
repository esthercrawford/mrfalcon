"""Open bench tray, units mm. Run from this directory using CadQuery and trimesh."""
import cadquery as cq
import trimesh as tr

W, D, H = 210., 140., 25.
wall, floor = 2., 1.6
row_depth = 50.
small_width = (W - 4 * wall) / 3
back_depth = D - row_depth - 3 * wall
name = "Assembly-Tray-210"

def rounded(w, d, h, radius):
    return (cq.Workplane("XY").box(w, d, h, centered=(True, True, False))
            .edges("|Z").fillet(radius))

tray = rounded(W, D, H, 11).edges("<Z").chamfer(.55)
pockets = [(0., D/2-wall-back_depth/2, W-2*wall, back_depth)]
for i in (-1, 0, 1):
    pockets.append((i*(small_width+wall), -D/2+wall+row_depth/2,
                    small_width, row_depth))
for x, y, width, depth in pockets:
    cutter = rounded(width, depth, H+1, 9).edges("<Z").fillet(6)
    tray = tray.cut(cutter.translate((x,y,floor)))
tray = tray.edges(">Z").fillet(.65)
part = tray.val()
assert part.isValid() and len(part.Solids()) == 1 and H <= 38.1
cq.exporters.export(tray, name+".step")
part.exportStl(name+".stl", tolerance=.035, angularTolerance=.12, relative=False)
m = tr.load(name+".stl")
assert m.is_volume and m.body_count == 1 and m.euler_number == 2
assert max(abs(m.extents - [W,D,H])) < .02 and abs(m.bounds[0,2]) < .001
assert abs(m.volume/part.Volume()-1) < .001
assert len(tray.section(H/2).wires().vals()) == 5
print(m.bounds, len(m.faces), 'triangles', round(m.volume*.00124,1), 'g solid PLA')
print(pockets)
