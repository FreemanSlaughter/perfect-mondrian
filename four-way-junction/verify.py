"""Exact verification of a perfect integer Mondrian square with a four-way junction.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Usage: python3 verify.py coordinates.csv [additional.csv ...]
No external packages are required. CSV columns: id,x,y,width,height.
"""

import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(path):
    path = Path(path)
    with path.open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        require(reader.fieldnames == ["id", "x", "y", "width", "height"], "Unexpected CSV header")
        rows = [tuple(int(row[key]) for key in reader.fieldnames) for row in reader]
    require(len(rows) >= 4, "At least four tiles are required")
    require([row[0] for row in rows] == list(range(1, len(rows) + 1)), "Invalid tile IDs")
    right = max(x + w for _, x, y, w, h in rows)
    top = max(y + h for _, x, y, w, h in rows)
    require(right == top and right > 0, "Canvas is not a positive square")
    side = right
    area = rows[0][3] * rows[0][4]
    require(area > 0, "Nonpositive area")
    shapes = set()
    corners = defaultdict(list)
    coordinate_gcd = side
    for i, x, y, w, h in rows:
        require(w > 0 and h > 0, f"Nonpositive dimensions for tile {i}")
        require(0 <= x < x + w <= side and 0 <= y < y + h <= side,
                f"Tile {i} lies outside the square")
        require(w * h == area, f"Wrong area for tile {i}")
        shape = tuple(sorted((w, h)))
        require(shape not in shapes, f"Repeated shape at tile {i}")
        shapes.add(shape)
        for coordinate in (x, y, w, h):
            coordinate_gcd = math.gcd(coordinate_gcd, coordinate)
        for point, quadrant in [((x, y), "NE"), ((x + w, y), "NW"),
                                ((x + w, y + h), "SW"), ((x, y + h), "SE")]:
            corners[point].append({"tile": i, "quadrant": quadrant})
    pair_count = 0
    for first, second in combinations(rows, 2):
        i, x, y, w, h = first
        j, a, b, c, d = second
        require(x + w <= a or a + c <= x or y + h <= b or b + d <= y,
                f"Interior overlap between tiles {i} and {j}")
        pair_count += 1
    require(len(rows) * area == side * side, "Tile areas do not cover the canvas area")
    crossings = []
    for (x, y), touching in sorted(corners.items()):
        if not (0 < x < side and 0 < y < side and len(touching) == 4):
            continue
        require({item["quadrant"] for item in touching} == {"NE", "NW", "SE", "SW"},
                "Crossing does not occupy four distinct quadrants")
        crossings.append({
            "x": x, "y": y,
            "normalized_x": str(Fraction(x, side)),
            "normalized_y": str(Fraction(y, side)),
            "tiles": touching,
        })
    require(crossings, "No interior four-way junction")
    return {
        "file": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "verified": True,
        "tile_count": len(rows),
        "side_length": side,
        "common_area": area,
        "unordered_pairs_checked": pair_count,
        "coordinate_gcd": coordinate_gcd,
        "four_way_junctions": crossings,
        "all_shapes_distinct_up_to_rotation": True,
        "complete_coverage": True,
        "global_minimality_proved": False,
    }


if __name__ == "__main__":
    require(len(sys.argv) > 1, "Usage: python3 verify.py coordinates.csv [additional.csv ...]")
    print(json.dumps([verify(name) for name in sys.argv[1:]], indent=2))
