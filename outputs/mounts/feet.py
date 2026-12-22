"""Check the fixed forepaw dowels and their shell entries."""

import numpy as np

from build import cq, inter, out

for sign, label in [(-1, "L"), (1, "R")]:
    foot = inter(cq.Shape.importBrep(str(out / (label + "-forepaw.brep"))))
    chest = inter(cq.Shape.importBrep(str(out / "front.brep")))
    for t in np.linspace(0, 2 * np.pi, 25):

        def ray(f, r, sign=sign, t=t):
            return f((sign * 30 + r * np.cos(t), 0, 6.5 + r * np.sin(t)), (0, -1, 0))

        assert abs(ray(foot, 1.60)[0] - 49.55) < 0.01
        assert ray(foot, 1.75)[0] < 47
        assert not any(31 < y < 50 for y in ray(chest, 1.8))
        assert len(ray(chest, 1.9)) >= 2
    print(label, "forepaw pin path and blind seat pass")
