"""H1 hidden trim mounts. All coordinates in the revision I assembly frame, mm."""

from pathlib import Path

import cadquery as cq
import trimesh as tr
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepTools import BRepTools

from probe import inter, load

out = Path("H1")
out.mkdir(exist_ok=True)


def export(s, name):
    assert s.isValid() and len(s.Solids()) == 1, name
    s = s.Solids()[0]
    s.exportBrep(str(out / (name + ".brep")))
    BRepTools.Clean_s(s.wrapped)
    BRepMesh_IncrementalMesh(s.wrapped, 0.009, False, 0.043, True).Perform()
    v, f = s.tessellate(0.012, 0.055)
    m = tr.Trimesh([q.toTuple() for q in v], f)
    print(name, len(m.faces), m.is_volume, m.body_count, m.bounds[0], flush=True)
    assert m.is_volume and m.body_count == 1
    m.export(out / (name + ".stl"))
    assert tr.load(out / (name + ".stl")).is_volume


def bore(p, d, diam, length):
    return cq.Solid.makeCylinder(diam / 2, length, p, d)


# Assembly clearance normal to each insertion axis
offset = {"haunch": 0.60, "hind": 1.15}
# pin centers (Y,Z)
sites = {"haunch": [(42, 28), (51, 56)], "hind": [(-23, 13), (-11, 13)]}
# Foreleg ports (absolute X,Z)
ports = [(33, 32), (39, 54)]


def front_socket(paw, side):
    # Entry vector (0, .35, 1). Ellipses include allowance for the swept toe.
    wires = []
    for z, x, y, rx, ry in [
        (9.72, 34, 56, 14.65, 14.65),
        (12, 34, 56, 15.56, 15.32),
        (16, 33.9, 55.9, 16.62, 15.99),
        (20, 33.6, 55.3, 17.34, 16.45),
        (25, 33.5, 54, 17.89, 16.9),
        (32, 33.6, 51.9, 18.4, 17.4),
        (35, 33.6, 51, 18.7, 17.8),
    ]:
        wires.append(cq.Workplane("XY", origin=(side * x, -y, z)).ellipse(rx, ry).val())
    return paw.cut(cq.Solid.makeLoft(wires))


def main():
    chest = {"haunch": load(443), "hind": load(445)}
    for side, label, n in [(-1, "L", 0), (1, "R", 15)]:
        for key, i in [("haunch", 455), ("hind", 459)]:
            s = load(i + n).translate((side * offset[key], 0, 0))
            ray = inter(s)
            for y, z in sites[key]:
                x, outer = ray((0, y, z), (side, 0, 0))
                print(label, key, y, z, x, outer, flush=True)
                assert outer - x > 6.5
                s = s.cut(bore((side * (x - 4), y, z), (side, 0, 0), 3.35, 8.6))
                chest[key] = chest[key].cut(
                    bore((side * (x - 10), y, z), (side, 0, 0), 4.85, 14)
                )
            export(s, label + "-" + key)
        for x, z in ports:
            chest["hind"] = chest["hind"].cut(
                bore((side * x, -32, z), (0, -1, 0), 4, 30)
            )
        foot = front_socket(load(467 + n), side).translate((0, -0.5, 0))
        # Fixed 3 x 8 dowel runs from Y -41.2 to -49.2 at the paw heel.
        foot = foot.cut(bore((side * 30, -38, 6.5), (0, -1, 0), 3.35, 11.55))
        chest["hind"] = chest["hind"].cut(
            bore((side * 30, -31, 6.5), (0, -1, 0), 3.7, 19)
        )
        export(foot, label + "-forepaw")
    export(chest["haunch"], "rear")
    export(chest["hind"], "front")


if __name__ == "__main__":
    main()
