"""Verify exact perfect hexagon certificates using integer geometry only.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Usage: python3 verify.py certificate.csv [certificate2.csv ...]
The JSON report is written to stdout. No third-party dependencies are required.
This checker does not import either generator or its construction recipes.
"""

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def metric_squared(a, b):
    x, y = subtract(a, b)
    return x * x + x * y + y * y


def signed_area_triangles(poly):
    return sum(cross(poly[i], poly[(i + 1) % 4]) for i in range(4))


def congruence_signature(poly):
    """Canonical full distance data under cyclic order and its reversal."""
    signatures = []
    for step in (-1, 1):
        for start in range(4):
            order = [poly[(start + step * i) % 4] for i in range(4)]
            signatures.append(tuple(metric_squared(order[i], order[j])
                                    for i, j in combinations(range(4), 2)))
    return min(signatures)


def separated(p, q):
    """Exact separating-axis criterion for convex polygons in lattice coordinates."""
    for polygon in (p, q):
        for i in range(4):
            dx, dy = subtract(polygon[(i + 1) % 4], polygon[i])
            nx, ny = -dy, dx
            pp = [nx * x + ny * y for x, y in p]
            qq = [nx * x + ny * y for x, y in q]
            if max(pp) <= min(qq) or max(qq) <= min(pp):
                return True
    return False


def direction(edge):
    x, y = edge
    require((x, y) != (0, 0), "Zero-length edge")
    if y == 0:
        return 0
    if x == 0:
        return 1
    require(x + y == 0, "Edge is not along a triangular-lattice direction")
    return 2


def verify_csv(path):
    path = Path(path)
    with path.open(newline="", encoding="utf-8") as source:
        reader = csv.reader(source)
        expected = ["id"] + [f"{axis}{i}" for i in range(4) for axis in ("x", "y")]
        require(next(reader) == expected, "Unexpected CSV header")
        rows = [[int(value) for value in row] for row in reader]
    require(len(rows) >= 2, "Partition must be nontrivial")
    require(all(len(row) == 9 for row in rows), "Each tile needs four vertices")
    require([row[0] for row in rows] == list(range(1, len(rows) + 1)),
            "Tile IDs must be consecutive")
    polygons = [tuple((row[1 + 2 * i], row[2 + 2 * i]) for i in range(4))
                for row in rows]
    side = max(max(abs(x), abs(y), abs(x + y)) for poly in polygons for x, y in poly)
    require(side > 0, "Canvas side must be positive")
    areas, shapes, side_pairs = [], set(), set()
    orientations = Counter()
    coordinate_gcd = 0
    for index, poly in enumerate(polygons, 1):
        for x, y in poly:
            require(max(abs(x), abs(y), abs(x + y)) <= side, "Vertex outside canvas")
            coordinate_gcd = math.gcd(coordinate_gcd, math.gcd(x, y))
        edges = [subtract(poly[(i + 1) % 4], poly[i]) for i in range(4)]
        turns = [cross(edges[i], edges[(i + 1) % 4]) for i in range(4)]
        require(all(t > 0 for t in turns) or all(t < 0 for t in turns),
                f"Tile {index} is not a strictly convex cyclic quadrilateral")
        require(tuple(poly[0][i] + poly[2][i] for i in (0, 1)) ==
                tuple(poly[1][i] + poly[3][i] for i in (0, 1)),
                f"Tile {index} is not a parallelogram")
        edge_directions = [direction(edge) for edge in edges]
        orientations[tuple(sorted(set(edge_directions)))] += 1
        sides = tuple(sorted(max(abs(x), abs(y)) for x, y in edges[:2]))
        require(sides not in side_pairs, f"Repeated side pair at tile {index}")
        side_pairs.add(sides)
        signature = congruence_signature(poly)
        require(signature not in shapes, f"Congruent pair at tile {index}")
        shapes.add(signature)
        area = abs(signed_area_triangles(poly))
        require(area == 2 * sides[0] * sides[1], "Area and side product disagree")
        areas.append(area)
    require(len(set(areas)) == 1, "Unequal tile areas")
    require(sum(areas) == 6 * side * side, "Tile areas do not total the hexagon area")
    pairs = 0
    for i, j in combinations(range(len(polygons)), 2):
        require(separated(polygons[i], polygons[j]),
                f"Interior overlap between tiles {i + 1} and {j + 1}")
        pairs += 1
    require(len(orientations) == 3 and len(set(orientations.values())) == 1,
            "Orientation counts disagree with the lozenge invariant")
    return {
        "file": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "verified": True,
        "side_length": side,
        "piece_count": len(polygons),
        "common_area_elementary_triangles": areas[0],
        "total_area_elementary_triangles": sum(areas),
        "unordered_pairs_checked": pairs,
        "distinct_congruence_signatures": len(shapes),
        "orientation_counts": {str(key): value for key, value in sorted(orientations.items())},
        "coordinate_gcd": coordinate_gcd,
        "checks": ["integer vertices", "strict convexity", "lattice directions",
                   "parallelogram identities", "equal exact areas", "canvas containment",
                   "pairwise interior disjointness", "full area coverage",
                   "noncongruence including reflections", "balanced orientations"],
        "global_minimality_proved": False,
    }


if __name__ == "__main__":
    require(len(sys.argv) >= 2, "Usage: python3 verify.py certificate.csv [certificate2.csv ...]")
    print(json.dumps([verify_csv(path) for path in sys.argv[1:]], indent=2))
