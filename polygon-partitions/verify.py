#!/usr/bin/env python3
"""Verify the supplied perfect polygon partitions using exact integers.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu.

Usage: python verify.py partitions.json
No third-party dependencies are required. The verifier reads the vertex
certificates and does not use the construction algorithms or seed tilings.
"""

import json
from itertools import combinations
from math import isqrt
from pathlib import Path
import sys


def cross(a, b, c):
    return ((b[0] - a[0]) * (c[1] - a[1])
            - (b[1] - a[1]) * (c[0] - a[0]))


def edges(p):
    return zip(p, p[1:] + p[:1])


def area2(p):
    return sum(a[0] * b[1] - a[1] * b[0] for a, b in edges(p))


def distance2(a, b, metric):
    x, y = a[0] - b[0], a[1] - b[1]
    return x*x + y*y + (x*y if metric == 'triangular_lattice' else 0)


def side_lengths(p, metric):
    lengths = []
    for a, b in edges(p):
        dx, dy = b[0] - a[0], b[1] - a[1]
        if metric == 'triangular_lattice':
            assert dx == 0 or dy == 0 or dx + dy == 0
        q = distance2(a, b, metric)
        s = isqrt(q)
        assert s > 0 and s*s == q, 'Noninteger Euclidean side length'
        lengths.append(s)
    return lengths


def check_polygon(p, metric):
    assert len(p) >= 3 and len(set(map(tuple, p))) == len(p)
    assert all(len(v) == 2 for v in p), 'Vertices must have two coordinates'
    assert all(type(c) is int for v in p for c in v)
    # Local left turns alone can also occur in a self-intersecting polygon.
    # Strict supporting half-planes certify the global convex boundary.
    assert all(cross(p[i], p[(i+1) % len(p)], p[j]) > 0
               for i in range(len(p)) for j in range(len(p))
               if j not in (i, (i+1) % len(p))), 'Polygon is not strictly convex CCW'
    assert area2(p) > 0
    return side_lengths(p, metric)


def congruence_signature(p, metric):
    """All squared distances, up to cyclic shifts and reversed vertex order.

    A congruence between strictly convex polygons preserves their cyclic
    vertex order up to reversal. A complete distance matrix determines a
    finite point configuration up to Euclidean isometry.
    """
    signatures = []
    for ordered in (p, list(reversed(p))):
        for k in range(len(p)):
            q = ordered[k:] + ordered[:k]
            signatures.append(tuple(distance2(a, b, metric)
                                    for a in q for b in q))
    return len(p), min(signatures)


def interiors_disjoint(p, q):
    """Exact separating-axis test in the coordinate plane.

    Invertible conversion to physical Cartesian coordinates preserves
    containment, intersection, and separating lines.
    """
    for a, b in list(edges(p)) + list(edges(q)):
        nx, ny = a[1] - b[1], b[0] - a[0]
        pp = [nx*x + ny*y for x, y in p]
        qq = [nx*x + ny*y for x, y in q]
        if max(pp) <= min(qq) or max(qq) <= min(pp):
            return True
    return False


def verify(record):
    metric = record['metric']
    assert metric in ('cartesian', 'triangular_lattice')
    canvas, tiles = record['canvas'], record['tiles']
    assert len(tiles) >= 2
    sides = check_polygon(canvas, metric)
    target = record['common_double_area']
    signatures = []
    for tile in tiles:
        check_polygon(tile, metric)
        assert area2(tile) == target
        assert all(cross(a, b, p) >= 0
                   for a, b in edges(canvas) for p in tile), 'Tile outside canvas'
        signatures.append(congruence_signature(tile, metric))
    assert len(set(signatures)) == len(tiles), 'Congruent tiles'
    assert all(interiors_disjoint(p, q) for p, q in combinations(tiles, 2))
    assert sum(map(area2, tiles)) == area2(canvas)
    # Finite unions of closed polygons are closed. A missing canvas point
    # would leave a relative open neighborhood of positive area uncovered.
    # Containment, disjoint interiors and exact total area prove coverage.
    return {'name': record['name'], 'tile_count': len(tiles),
            'canvas_side_lengths': sides, 'common_double_area': target,
            'status': 'PASS'}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O or -OO so all verification checks are enabled')
    filename = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('partitions.json')
    data = json.loads(filename.read_text())
    results = [verify(record) for record in data['partitions']]
    print(json.dumps(results, indent=2))
