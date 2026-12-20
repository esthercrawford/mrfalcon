# Mr Falcon · Will the spring mounts flex?

**First-pass finding** — At the assumed material stiffness, a 2 N pull bends either mount less than 0.004 mm in this local model. Tightening the pivot screw deserves more attention. An illustrative 10 N screw preload produced about 0.047 mm of axial closure on the upper mount. I would test the screw and sleeve stack before adding any reinforcing plastic.

Onshape support study · Power-loss model · [Assembly and test plan](../support/README.md)

Calculated movement of the two mounts at 8 degrees chin up

## What this tells us

Finite element analysis divides a part into small shapes, here triangular pyramids called tetrahedra. The solver uses material stiffness, loads and constraints to predict how the connected pieces move. The dark blue region at the clamp is held fixed. Warmer colors show more movement. One micrometer (µm) is 0.001 mm. The colors show displacement, not a rating of how close the material is to breaking.

| Test | Upper mount | Lower mount |
|---|---:|---:|
| Peak movement at 8° chin up, 2 N pull | 0.00262 mm | 0.00078 mm |
| Largest movement over five directions, 2 N pull | 0.00374 mm | 0.00078 mm |
| Screw preload example alone, 10 N, axial closure at load patches | 0.0471 mm | 0.0155 mm |

**Why compare those cases?** The spring acts roughly along each support. Tightening a screw draws the two arms of a fork together. Those loads act in different directions. The screw figure measures weighted approach of its load surfaces, not a direct reading of the narrowest gap. The proposed 7 mm sleeve has 0.6 mm total slack between the 7.6 mm ears. It will not intercept the first part of that squeeze. The 10 N value is a sensitivity test, not a torque instruction or a measured preload.

**Next physical test.** Print one upper joint sample in the intended orientation. Measure the ear spacing before assembly. Fit the actual screw, spacers, polished sleeve and spring eye with the spring unloaded. Verify retention separately from free rotation. Check spacing again under controlled tightening and after a sustained hold. If tightening changes eye freedom, trial a fitted shoulder or compression spacer that bears against both sides without squeezing the moving parts. Check the bearing area, actual fit and thread retention before modifying the master. Keep the head supported and the drive off.

## Calculation details

The [upper](upper-submodel.step) and [lower](lower-submodel.step) STEP files are analysis cutouts only. The local origin is each spring pin center and X follows the pin. Geometry was reconstructed from the saved feature dimensions. The solid volumes of 3,176.36 and 1,472.70 mm³ match the net additions in [Onshape](../support/Nominal.txt). The upper mount includes the 0.5 mm side extension at its root. The model fixes the interface to each original clamp. A flexible parent clamp would add movement. Bore diameters are 3.5 mm on the clearance side and 2.6 mm on the pilot side.

- **Material.** Linear, isotropic solid with assumed Young's modulus 1,500 MPa and Poisson ratio 0.35. These are uncalibrated screening inputs. No spool data or strength limit was assumed. With unchanged loads, halving this modulus doubles the calculated deflections.
- **Spring.** A 2 N force exceeds the nominal 1.36 N near the stop in the [motion study](../support/results.txt). The bore surfaces share the load according to the pin lever arms. A cosine weight distributes parallel force over each loaded half-bore. Five directions represent −13.74°, −8°, neutral, +8° and +13.74°. This intentionally holds force constant to compare directions.
- **Screw.** Separate equal and opposite axial loads of 10 N act on the underside of the head and the pilot surface. The head patch uses face centroids within a 2.8 mm radius. No explicit fastener, thread contact, friction or sleeve contact is solved. The two mesh sizes give 0.0445 and 0.0471 mm upper closure. Actual preload could be very different.
- **Limits.** First-order tetrahedra can underestimate bending. This screen omits layer adhesion, infill paths, residual stress, wear, creep, fatigue, shock, heat, thread stripping, real clearances and full assembly flexibility. It cannot certify strength, stop impact or power-loss behavior.

## Numerical checks

The table reports the largest calculated displacement across the five spring directions. Mesh size is a target maximum, with local curvature refinement.

| Mesh size | Upper elements | Upper peak | Lower elements | Lower peak |
|---|---:|---:|---:|---:|
| 1.20 mm | 13,570 | 3.515 µm | 8,911 | 0.724 µm |
| 0.85 mm | 33,595 | 3.654 µm | 22,608 | 0.755 µm |
| 0.60 mm | 91,321 | 3.741 µm | 58,196 | 0.779 µm |

The final refinement changed peak displacement by 2.4% and 3.2%. In contrast, the highest single-element equivalent stress rose from about 0.14 to 0.19 MPa in both parts. The local peaks are mesh sensitive. No strength margin is claimed. Summed force and moment residuals in the spring runs were below 0.000001 N and 0.00001 N·mm. The upper coarse and medium mesh displacements also agreed with a separate direct linear solve to within 0.001%.

[Spring results](Results.csv) · [Screw sensitivity](Squeeze.csv) · [Reproducible solver](solve.py)

The study used [Gmsh](https://gmsh.info/) for meshing, [scikit-fem](https://scikit-fem.readthedocs.io/en/latest/listofexamples.html) for linear elasticity and a PyAMG-preconditioned conjugate gradient solve. Run the following in a scratch directory with a copy of the script. It writes local STEP and results files.

```sh
uv run --python 3.12 --with gmsh==4.15.2 --with scikit-fem==12.0.2 --with pyamg --with threadpoolctl python solve.py
uv run --python 3.12 --with gmsh==4.15.2 --with scikit-fem==12.0.2 --with pyamg --with threadpoolctl python solve.py --squeeze
```
