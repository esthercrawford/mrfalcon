"""Separate friction trial, holes parallel to X like the haunch sockets."""

from build import bore, cq, export

bar = cq.Solid.makeBox(2.8, 42, 14)
for y, d in zip((7, 21, 35), (4.70, 4.85, 5.00)):
    bar = bar.cut(bore((-1, y, 7), (1, 0, 0), d, 5))
bar = bar.cut(cq.Solid.makeBox(4, 3, 3, (-0.5, 0, 11)))
export(bar, "test-receiver")
block = cq.Solid.makeBox(8, 14, 14)
export(block.cut(bore((-1, 7, 7), (1, 0, 0), 3.35, 5.6)), "test-socket")
