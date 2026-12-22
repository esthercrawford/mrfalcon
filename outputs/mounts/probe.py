from pathlib import Path

import cadquery as cq
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector

src = Path("../../history/2026-12-12/work/prep/buildstudy/I")


def load(i):
    return cq.Shape.importBrep(str(src / f"v{i}.brep"))


def inter(s):
    t = IntCurvesFace_ShapeIntersector()
    t.Load(s.wrapped, 1e-6)

    def ray(o, d):
        t.Perform(gp_Lin(gp_Pnt(*o), gp_Dir(*d)), -120, 120)
        return [
            round(t.WParameter(i), 3)
            for i in range(1, t.NbPnt() + 1)
            if t.WParameter(i) > 0
        ]

    return ray
