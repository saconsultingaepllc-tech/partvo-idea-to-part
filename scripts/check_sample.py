"""Inspect only the fixed public Partvo sample. No downloads, CAD packages or keys."""
import collections
import hashlib
import io
import json
import math
from pathlib import Path
import re
import struct
import sys
import zipfile

SOURCE = "https://partvo.com/examples/agent-mounting-plate/example-files.zip"
EXPECTED = "d4fda1b4c91281481bb9350beaee7905c900c60719ac37715549ded6792bbffa"
if len(sys.argv) != 2:
    raise SystemExit("Pass the downloaded public plate ZIP as the only argument.")
with Path(sys.argv[1]).open("rb") as f:
    data = f.read(2000001)
if hashlib.sha256(data).hexdigest() != EXPECTED:
    raise SystemExit("File changed. Review the new sample before making any comparison.")
with zipfile.ZipFile(io.BytesIO(data)) as z:
    step = z.read("plate.step").decode()
    stl = z.read("plate.stl")
if "SI_UNIT(.MILLI.,.METRE.)" not in step:
    raise SystemExit("STEP units differ from the expected millimetres.")
entities = dict(re.findall(r"#(\d+) = ([^;]+);",step))
cylinders = []
for place, radius in re.findall(r"CYLINDRICAL_SURFACE\('',#(\d+),([.\d]+)\)",step):
    point, axis, _ = re.findall(r"#(\d+)",entities[place])
    if "(0.,0.,1.)" not in entities[axis]:
        raise SystemExit("Unexpected cylinder orientation.")
    coords = entities[point].split("('',(")[1].split("))")[0]
    x,y,_ = map(float,coords.split(","))
    cylinders.append((x,y,2*float(radius)))
cylinders.sort()
n = struct.unpack_from("<I",stl,80)[0]
if len(stl) != 84 + 50*n:
    raise SystemExit("Unexpected STL size.")
edges = collections.Counter()
vertices = set()
for i in range(n):
    tri=[struct.unpack_from("<3f",stl,84 + 50*i + 12 + 12*j) for j in range(3)]
    vertices.update(tri)
    for a,b in zip(tri,tri[1:]+tri[:1]):
        edges[tuple(sorted([a,b]))] += 1
dimensions = [max(col)-min(col) for col in zip(*vertices)]
rims = []
for x,y,diameter in cylinders:
    near = [v for v in vertices if abs(math.hypot(v[0]-x,v[1]-y)-diameter/2)<0.0001]
    rims.append(len(set(v[2] for v in near)))
if cylinders != [(x,y,4.0) for x in (-35.0,35.0) for y in (-15.0,15.0)]:
    raise SystemExit("The STEP cylinder locations or diameters differ.")
if any(abs(a-b) > 0.0001 for a,b in zip(dimensions, [90,50,5])):
    raise SystemExit("The STL bounds do not match the example.")
if any(c != 2 for c in edges.values()) or rims != [2,2,2,2]:
    raise SystemExit("Unexpected mesh edge count or hole rim heights.")
print(json.dumps({
    "archive_sha256": EXPECTED,
    "public_sample": SOURCE,
    "step_holes_xy_diameter_mm": cylinders,
    "stl_bounds_assuming_mm": dimensions,
    "stl_triangles": n,
    "stl_edges_with_incidence_other_than_two": 0,
    "stl_rim_heights_per_hole": rims,
    "scope": "Only this published example was checked. Physical fit is untested."
}, indent=2))
