#!/usr/bin/env python3
"""Exact perfect trapezoid and pentagon from a perfect Mondrian square.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu.

All coordinates are in the triangular-lattice basis
e1=(1,0), e2=(1/2,sqrt(3)/2).
Shoelace double area counts unit equilateral triangles.
Only Python's standard library is required.

The 24-tile seed is Victor Tao's construction in:
https://github.com/platers/mondrian-problem/tree/
9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect
"""

import json
from itertools import combinations
from math import isqrt
from pathlib import Path

D = 4_435_200
GRID = 275
WIDTH_UNITS = (
    768, 1280, 14080, 1408, 12672, 1584, 11088, 1848,
    7700, 1540, 5775, 1925, 4200, 1575, 1920, 6720,
    1680, 3465, 2688, 1792, 2240, 5040, 5376, 8960,
)


# Ho Kim original 42-tile integer square certificate.
# https://github.com/skyho0526/perfect-mondrian-partition/blob/
# 17e4caa35884f07043b6e4f767c47334f754e091/PerfectMondrian/Final.lean
ORIGINAL_SIDE = 1366041600
ORIGINAL_RECTANGLES = (
    (0, 357772800, 62092800, 1073318400),
    (62092800, 357772800, 180633600, 732582400),
    (0, 0, 124185600, 357772800),
    (884352000, 196355775, 1012802560, 542249400),
    (180633600, 357772800, 312345600, 695101440),
    (124185600, 35777280, 262169600, 357772800),
    (836183040, 905612400, 977478656, 1220061150),
    (62092800, 766656000, 206976000, 1073318400),
    (312345600, 357772800, 462873600, 652935360),
    (1214653440, 122984400, 1366041600, 416469900),
    (0, 1073318400, 151782400, 1366041600),
    (262169600, 76026720, 419865600, 357772800),
    (206976000, 804988800, 372556800, 1073318400),
    (1199514624, 1019957400, 1366041600, 1286762400),
    (151782400, 1073318400, 325248000, 1329451200),
    (462873600, 357772800, 643507200, 603741600),
    (419865600, 122984400, 609100800, 357772800),
    (372556800, 849710400, 571253760, 1073318400),
    (1012802560, 196355775, 1214653440, 416469900),
    (325248000, 1073318400, 533406720, 1286762400),
    (977478656, 1019957400, 1199514624, 1220061150),
    (643507200, 357772800, 884352000, 542249400),
    (571253760, 905612400, 836183040, 1073318400),
    (609100800, 196355775, 884352000, 357772800),
    (533406720, 1073318400, 836183040, 1220061150),
    (1012802560, 416469900, 1366041600, 542249400),
    (977478656, 905612400, 1366041600, 1019957400),
    (609100800, 122984400, 1214653440, 196355775),
    (533406720, 1220061150, 1199514624, 1286762400),
    (643507200, 542249400, 1366041600, 603741600),
    (571253760, 849710400, 1366041600, 905612400),
    (462873600, 603741600, 1366041600, 652935360),
    (419865600, 76026720, 1366041600, 122984400),
    (372556800, 804988800, 1366041600, 849710400),
    (325248000, 1286762400, 1366041600, 1329451200),
    (312345600, 652935360, 1366041600, 695101440),
    (262169600, 35777280, 1366041600, 76026720),
    (206976000, 766656000, 1366041600, 804988800),
    (180633600, 695101440, 1366041600, 732582400),
    (151782400, 1329451200, 1366041600, 1366041600),
    (124185600, 0, 1366041600, 35777280),
    (62092800, 732582400, 1366041600, 766656000),
)


def seed():
    skyline = [0] * (D // GRID)
    area = D * D // 24
    rectangles = []
    for count in WIDTH_UNITS:
        y = min(skyline)
        column = skyline.index(y)
        width = count * GRID
        height, remainder = divmod(area, width)
        assert remainder == 0
        assert skyline[column:column + count] == [y] * count
        rectangles.append((column * GRID, y, width, height))
        skyline[column:column + count] = [y + height] * count
    assert skyline == [D] * len(skyline)
    return rectangles


def transformed_block(scale_x, scale_y, offset_y=0):
    result = []
    for x, y, width, height in seed():
        x, y = scale_x * x, scale_y * y + offset_y
        width, height = scale_x * width, scale_y * height
        result.append([(x, y), (x + width, y),
                       (x + width, y + height), (x, y + height)])
    return result


def cross(a, b, c):
    return ((b[0] - a[0]) * (c[1] - a[1])
            - (b[1] - a[1]) * (c[0] - a[0]))


def double_area(polygon):
    return sum(a[0] * b[1] - a[1] * b[0]
               for a, b in zip(polygon, polygon[1:] + polygon[:1]))


def side_lengths(polygon):
    result = []
    for a, b in zip(polygon, polygon[1:] + polygon[:1]):
        x, y = b[0] - a[0], b[1] - a[1]
        assert x == 0 or y == 0 or x + y == 0
        squared = x * x + x * y + y * y
        length = isqrt(squared)
        assert length > 0 and length * length == squared
        result.append(length)
    return result


def verify(canvas, tiles, common_area):
    assert all(cross(canvas[i - 1], canvas[i],
                     canvas[(i + 1) % len(canvas)]) > 0
               for i in range(len(canvas)))
    canvas_sides = side_lengths(canvas)
    signatures = []
    bounds = []
    for tile in tiles:
        assert all(isinstance(value, int) for p in tile for value in p)
        assert all(cross(tile[i - 1], tile[i],
                         tile[(i + 1) % len(tile)]) > 0
                   for i in range(len(tile)))
        assert double_area(tile) == common_area
        assert all(cross(a, canvas[(i + 1) % len(canvas)], point) >= 0
                   for i, a in enumerate(canvas) for point in tile)
        # Unequal sorted side multisets suffice to rule out congruence.
        signatures.append((len(tile), tuple(sorted(side_lengths(tile)))))
        bounds.append([(min(values), max(values)) for values in
                       zip(*[(x, y, x + y) for x, y in tile])])
    assert len(set(signatures)) == len(tiles)
    # These are all edge-normal axes for convex polyiamonds.
    assert all(any(b <= c or d <= a
                   for (a, b), (c, d) in zip(p, q))
               for p, q in combinations(bounds, 2))
    # Closed tiles have disjoint interiors, are contained in the canvas,
    # and have its exact total area. They therefore cover the canvas.
    assert sum(map(double_area, tiles)) == double_area(canvas)
    return canvas_sides


def certificates():
    trapezoid = [(0, 0), (D, 0), (D, 12 * D), (0, 13 * D)]
    trapezoid_tiles = transformed_block(1, 12)
    trapezoid_tiles.append([(0, 12 * D), (D, 12 * D), (0, 13 * D)])
    pentagon = [(0, 0), (169 * D, 0), (169 * D, 12 * D),
                (156 * D, 25 * D), (0, 25 * D)]
    pentagon_tiles = transformed_block(169, 12)
    pentagon_tiles += transformed_block(156, 13, 12 * D)
    pentagon_tiles.append([(156 * D, 12 * D), (169 * D, 12 * D),
                           (156 * D, 25 * D)])
    n = ORIGINAL_SIDE
    original_tiles = [[(x0, 21 * y0), (x1, 21 * y0),
                       (x1, 21 * y1), (x0, 21 * y1)]
                      for x0, y0, x1, y1 in ORIGINAL_RECTANGLES]
    original_tiles.append([(0, 21 * n), (n, 21 * n), (0, 22 * n)])
    original_canvas = [(0, 0), (n, 0), (n, 21 * n), (0, 22 * n)]
    return [('trapezoid25', trapezoid, trapezoid_tiles, D * D),
            ('pentagon49', pentagon, pentagon_tiles, 169 * D * D),
            ('trapezoid43', original_canvas, original_tiles, n * n)]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O or -OO so all verification checks are enabled')
    for name, canvas, tiles, area in certificates():
        sides = verify(canvas, tiles, area)
        data = dict(description=f'Perfect {name} convex-polyiamond partition',
                    basis='e1=(1,0), e2=(1/2,sqrt(3)/2)',
                    canvas=canvas, canvas_side_lengths=sides,
                    tile_count=len(tiles), common_area_in_unit_triangles=area,
                    seed_side=ORIGINAL_SIDE if name == 'trapezoid43' else D, tiles=tiles)
        path = Path(__file__).with_name(name + '_from_mondrian.json')
        path.write_text(json.dumps(data, indent=2) + '\n')
        print(f'{name}: all {len(tiles)} tiles verified exactly')
        print(f'  canvas sides: {sides}')
        print(f'  common area in unit triangles: {area}')
        print(f'  certificate: {path}')
