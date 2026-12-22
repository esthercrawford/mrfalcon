import manifold3d as md
import numpy as np

from build import (
    BRepMesh_IncrementalMesh,
    BRepTools,
    cq,
    inter,
    load,
    out,
    ports,
    sites,
    tr,
)


def read(path):
    m = tr.load(path)
    assert m.is_volume and m.body_count == 1
    return md.Manifold(
        md.Mesh64(np.array(m.vertices), np.array(m.faces, dtype="uint64"))
    )


def check(a, b, axis, ts, label):
    vals = [(a.translate(np.array(axis) * t) ^ b).volume() for t in ts]
    print(label, round(max(vals), 5), ts[np.argmax(vals)], flush=True)
    if max(vals) > 0.001:
        errors.append(label)


errors = []
F = read(out / "front.stl")
R = read(out / "rear.stl")
for side, l, i in [(-1, "L", 463), (1, "R", 478)]:
    A = read(out / (l + "-haunch.stl"))
    B = read(out / (l + "-hind.stl"))
    P = read(out / (l + "-forepaw.stl"))
    s = load(i)
    BRepTools.Clean_s(s.wrapped)
    BRepMesh_IncrementalMesh(s.wrapped, 0.009, False, 0.043, True).Perform()
    v, f = s.tessellate(0.012, 0.055)
    leg = tr.Trimesh([q.toTuple() for q in v], f)
    L = md.Manifold(
        md.Mesh64(np.array(leg.vertices), np.array(leg.faces, dtype="uint64"))
    ).translate((0, -0.5, 0))
    check(L, P, (0, 0.35, 1), list(range(23)), l + " leg-paw")
    for a, b, label in [
        (A, R, "haunch-rear"),
        (A, F, "haunch-front"),
        (B, A, "hind-haunch"),
        (B, F, "hind-front"),
        (B, R, "hind-rear"),
        (B, P, "hind-forepaw"),
        (B, L, "hind-leg"),
    ]:
        check(a, b, (side, 0, 0), [0, 0.5, 2, 5, 10, 20], l + " " + label)
    for a, label in [(P, "paw"), (L, "leg")]:
        check(a, F, (0, -1, 0), [0, 0.5, 2, 6, 15], l + " " + label + "-front")
assert not errors, errors
# Check blind socket floor, rigid pin path and adhesive coverage independently of mesh triangles.
for sign, label, n in [(-1, "L", 0), (1, "R", 15)]:
    for kind, shell in [("haunch", "rear"), ("hind", "front")]:
        part = inter(cq.Shape.importBrep(str(out / f"{label}-{kind}.brep")))
        skin = inter(cq.Shape.importBrep(str(out / f"{shell}.brep")))
        for y, z in sites[kind]:
            floor, outer = part((0, y, z), (sign, 0, 0))
            assert outer - floor > 2
            for angle in np.linspace(0, 2 * np.pi, 17):

                def point(r, y=y, z=z, angle=angle):
                    return (0, y + r * np.cos(angle), z + r * np.sin(angle))

                assert not any(a > floor - 10 for a in skin(point(2.4), (sign, 0, 0)))
                assert len(skin(point(2.5), (sign, 0, 0))) >= 2
                assert abs(part(point(1.6), (sign, 0, 0))[0] - floor) < 0.01
                assert part(point(1.7), (sign, 0, 0))[0] < floor - 2
                assert part(point(1.7), (sign, 0, 0))[-1] > floor + 1.5
            print(label, kind, y, z, "cap mm", round(outer - floor, 2))
    leg = inter(load(463 + n))
    chest = inter(cq.Shape.importBrep(str(out / "front.brep")))
    for x, z in ports:
        for t in np.linspace(0, 2 * np.pi, 17):
            p = (sign * x + 1.95 * np.cos(t), -32, z + 1.95 * np.sin(t))
            assert not chest(p, (0, -1, 0))
            assert len(leg(p, (0, -1, 0))) == 2
print("PASS")
