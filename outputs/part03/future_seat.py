"""Unreleased Part 03 geometry study. Run with CadQuery. No print files written."""
from pathlib import Path
from math import sqrt, pi
import cadquery as cq

A1 = Path(__file__).with_name("03-FalconDrive-A1.step")
MOTOR_Y = 37.83678151
BOSS_WIDTH = 15.0
TRAVEL = 0.65  # each way, conditional on belt fit
LIP_ID = 14.6
LIP_HEIGHT = 1.6
BOTTOM = 42.0


def cylinder(radius, z, height, x=0, y=0):
    return cq.Solid.makeCylinder(radius, height, (x, y, z))


def study():
    base = cq.importers.importStep(str(A1)).val()
    # Restore the old opening within the motor floor only, then cut the new oval.
    def oval(width, travel, z, depth):
        return (cq.Workplane("XY", origin=(0, MOTOR_Y, z))
                .slot2D(width + 2 * travel, width, 90).extrude(depth).val())

    floor = base.fuse(oval(14.4, 1, BOTTOM, 2.4)).clean()
    deck = floor.cut(oval(BOSS_WIDTH, TRAVEL, 41, 6))
    lip = cylinder(10, BOTTOM - LIP_HEIGHT, LIP_HEIGHT).cut(
        cylinder(LIP_ID / 2, 40, 3))
    return deck.fuse(lip).clean()


def check(deck):
    assert deck.isValid() and len(deck.Solids()) == 1
    # A 16 x 5 bearing stays at the original Z. Check contact at its outside edge.
    assert deck.intersect(cylinder(8, BOTTOM, 5)).Volume() < 1e-5
    overlap = deck.intersect(cylinder(8, BOTTOM - LIP_HEIGHT, LIP_HEIGHT))
    assert abs(overlap.Volume() - pi * (8**2 - (LIP_ID/2)**2) * LIP_HEIGHT) < .001
    assert deck.intersect(cylinder(5, 36, 6)).Volume() < 1e-5  # lower collar
    r = 15.5 / sqrt(2)
    web = r - (BOSS_WIDTH/2 + TRAVEL) - (1.25 + 1)
    assert web >= .5
    # Compare the full slot and a 0.4 mm border through the entire floor to A1.
    original = cq.importers.importStep(str(A1)).val()
    for x, y in ((r, 0), (-r, 0), (0, r), (0, -r)):
        region = (cq.Workplane("XY", origin=(x, MOTOR_Y + y, 41))
                  .slot2D(5.3, 3.3, 90).extrude(6).val())
        before = original.intersect(region)
        after = deck.intersect(region)
        assert before.Volume() > 1
        assert before.cut(after).Volume() + after.cut(before).Volume() < 1e-5
    contacts = []
    for dy in (-TRAVEL, 0, TRAVEL):
        # Hypothetical round boss, pending measurement.
        assert deck.intersect(cylinder(7.2, 41, 5, 0, MOTOR_Y+dy)).Volume() < 1e-5
        for x, y in ((r, 0), (-r, 0), (0, r), (0, -r)):
            def screw(radius, z, height):
                return cylinder(radius, z, height, x, MOTOR_Y + y + dy)
            assert deck.intersect(screw(1, 41, 5)).Volume() < 1e-5
            assert deck.intersect(screw(1.85, 44.4, 1.8)).Volume() < 1e-5
            contacts.append(deck.intersect(screw(1.85, 42, 2.4)).Volume()/2.4)
    assert min(contacts) > 2.26
    print(f"One solid. Web {web:.3f} mm. Minimum M2 contact {min(contacts):.3f} mm².")


if __name__ == "__main__":
    check(study())
