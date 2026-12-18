# Measurements and fit

Ask for the dimension that resolves the next uncertainty, not a complete intake form. Identify endpoints in plain language: outside edges, hole centers, reference face, or pin axis. Distinguish total spacing changes from moving each side. Preserve dimensions already measured or fit-tested.

For photographs, request a ruler or caliper in the plane of the feature with both endpoints visible. Use overall views for topology and close/side views for mating geometry. Perspective and obscured endpoints limit accuracy; pixel counts do not establish manufacturing tolerances. Label surfaces consistently across images, the brief, and the model.

Prioritize mating diameters, center spacing, insertion depth, wall thickness, fastener access, and motion envelopes. Establish offsets or diagonals before assuming symmetry. For hollow parts, define the opening direction, outer cross-section, wall/web thickness, and depth independently.

Separate a bearing surface from its connector: reinforcing the root must preserve axis location, engagement length, free ends, and clearance. Assess movement against measured mating geometry or a known clearance envelope. Otherwise mark full travel as awaiting a physical test.

Choose fit-test coupons that preserve the constraints being tested. Record revision/hash, absolute parameter values, material/process, orientation, and acceptance criteria. Give variants durable labels or a documented layout recoverable from photos. Diagnose insertion, motion, strength, and print-quality failures separately before requesting a revision through the chosen CAD workflow.

## Check two round holes with calipers

Measure on a straight line through both centers, on the same face. Check for chamfers or burrs. Let the two actual diameters be D1 and D2. The distance between centers equals the outside span minus (D1 + D2) / 2, or the inside gap plus (D1 + D2) / 2. Same-side edge spacing only matches center spacing when both diameters are equal.

For a 4 mm hole and a 6 mm hole, an outside span of 75 mm gives 70 mm center spacing. An independent inside gap measurement should be 65 mm. If the two results disagree beyond the accuracy of the measurements, check the reference edges before editing the CAD model.

From the skill root, run either example in Python 3.10 or newer.

```sh
python3 scripts/hole_spacing.py --inside 65 --diameters 4 6 --unit mm --target 70 --tolerance 0.1
python3 scripts/hole_spacing.py --outside 3.25 --diameters 0.25 0.25 --unit in
```

The second example gives 3 inches, or 76.2 mm. Use one unit per command. Tolerance applies to the difference between the calculated and target center spacing, inclusive. It does not account for measurement uncertainty, hole ovality or material shrinkage. The script exits with code 1 for a target miss and code 2 for invalid input.
