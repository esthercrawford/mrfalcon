"""H1 two-pin fit sample. Run from outputs/mounts with the H1 environment."""
import zipfile
import math
from build import cq, tr, export, inter, sites, bore

# Preserve both mating faces and the original bore directions and depths.
clip = cq.Solid.makeBox(44, 23, 42, (48, 35, 20))
shell, trim = [cq.Shape.importBrep(f"H1/{name}.brep").intersect(clip)
               for name in ("rear", "R-haunch")]
assert shell.intersect(trim).Volume() < 1e-6
assert sites["haunch"] == [(42, 28), (51, 56)]
print("Pin spacing", math.dist(*sites["haunch"]))
for y, z in sites["haunch"]:
    floor = inter(trim)((0, y, z), (1, 0, 0))[0]
    pin = bore((floor - 8.35, y, z), (1, 0, 0), 3, 8)
    for solid in shell, trim:
        assert solid.intersect(pin).Volume() < 1e-6
    for solid, x, length, diameter in [(shell, 48, 44, 4.85),
                                        (trim, 48, floor-48.01, 3.35)]:
        def overlap(d):
            return solid.intersect(bore((x, y, z), (1, 0, 0), d, length)).Volume()
        assert overlap(diameter-.01) < 1e-6 and overlap(diameter+.01) > .001
    print(y, z, "pin extent", floor-8.35, floor-.35)

# Translate only. Leave >12 mm between surfaces for the two 6 mm brims.
pieces = []
for part, dx, holes in [(shell, -20, -2), (trim, 20, 2)]:
    name = "trial-" + ("receiver" if dx < 0 else "anchor")
    export(part, name)
    m = tr.load(f"H1/{name}.stl")
    assert m.euler_number == holes
    m.apply_translation([dx, 0, 0])
    pieces.append(m)
assert pieces[1].bounds[0,0] - pieces[0].bounds[1,0] > 12
mesh = tr.util.concatenate(pieces)
mesh.apply_translation(-mesh.bounds.mean(0))
assert mesh.body_count == 2 and abs(mesh.extents[2]-42) < .001
print(mesh.bounds, mesh.volume)
with zipfile.ZipFile("Falcon-H1-Gauges-PLA.3mf") as src, zipfile.ZipFile(
        "Falcon-H1-TwoPin-PLA.3mf", "w", 8) as dst:
    for path in src.namelist():
        data = src.read(path).decode()
        if path.endswith("object_1.model"):
            vertices = ''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>' % tuple(v)
                               for v in mesh.vertices)
            faces = ''.join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(f)
                            for f in mesh.faces)
            data = (data.split("<mesh>")[0] + "<mesh><vertices>" + vertices +
                    "</vertices><triangles>" + faces + "</triangles></mesh>" +
                    data.split("</mesh>")[1])
        if path.endswith(("3dmodel.model", "model_settings.config")):
            data = (data.replace('face_count="4732"', f'face_count="{len(mesh.faces)}"')
                    .replace('value="7.0"', 'value="21.0"').replace("128 128 7.0", "128 128 21.0")
                    .replace("H1 Gauges", "H1 TwoPin").replace("H1-Gauges", "H1-TwoPin"))
        dst.writestr(path, data)
