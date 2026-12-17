"""Independent exact verification of a 24-piece strictly rectangular tiling.

This script uses only the Python standard library. Its embedded data comes
from platers/mondrian-problem, perfect/solution24.csv, after dividing x by
275 and y by 336. The resulting canvas is 16128 by 13200.

This verifies the construction and minimum integer canvas area within its
affine class. It does not replay the external exhaustive graph search used
to claim that this class is the unique minimum-piece pattern.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd
import json

WIDTH = 16128
HEIGHT = 13200
AREA = 8870400

# Tuples are x, y, width, height. The origin may be taken at the top left.
TILES = (
    (0, 0, 768, 11550),
    (768, 0, 1280, 6930),
    (2048, 0, 14080, 630),
    (2048, 630, 1408, 6300),
    (3456, 630, 12672, 700),
    (3456, 1330, 1584, 5600),
    (5040, 1330, 11088, 800),
    (5040, 2130, 1848, 4800),
    (6888, 2130, 7700, 1152),
    (14588, 2130, 1540, 5760),
    (6888, 3282, 5775, 1536),
    (12663, 3282, 1925, 4608),
    (6888, 4818, 4200, 2112),
    (11088, 4818, 1575, 5632),
    (768, 6930, 1920, 4620),
    (2688, 6930, 6720, 1320),
    (9408, 6930, 1680, 5280),
    (12663, 7890, 3465, 2560),
    (2688, 8250, 2688, 3300),
    (5376, 8250, 1792, 4950),
    (7168, 8250, 2240, 3960),
    (11088, 10450, 5040, 1760),
    (0, 11550, 5376, 1650),
    (7168, 12210, 8960, 990),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def collision_pairs(tiles):
    return [
        [i + 1, j + 1]
        for i, j in combinations(range(len(tiles)), 2)
        if sorted(tiles[i][2:]) == sorted(tiles[j][2:])
    ]


def verify():
    require(len(TILES) == 24, "incorrect tile count")
    require(WIDTH != HEIGHT, "canvas must be strictly rectangular")
    require(24 * AREA == WIDTH * HEIGHT, "incorrect total area")
    for tile in TILES:
        require(all(isinstance(v, int) for v in tile), "noninteger data")
        x, y, w, h = tile
        require(w > 0 and h > 0, "nonpositive side")
        require(0 <= x < x + w <= WIDTH, "horizontal containment")
        require(0 <= y < y + h <= HEIGHT, "vertical containment")
        require(w * h == AREA, "unequal tile area")
        require(w != h, "a tile is square")
    require(not collision_pairs(TILES), "congruent tiles")
    require(len({t[2] for t in TILES}) == 24, "repeated width")
    require(len({t[3] for t in TILES}) == 24, "repeated height")

    pair_checks = 0
    for a, b in combinations(TILES, 2):
        ax, ay, aw, ah = a
        bx, by, bw, bh = b
        require(ax + aw <= bx or bx + bw <= ax or
                ay + ah <= by or by + bh <= ay, "interior overlap")
        pair_checks += 1

    # A separate exhaustive check of the coordinate-induced cells.
    xs = sorted({0, WIDTH} | {a for x, y, w, h in TILES for a in (x, x + w)})
    ys = sorted({0, HEIGHT} | {a for x, y, w, h in TILES for a in (y, y + h)})
    cells = 0
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            covers = sum(x <= x0 < x1 <= x + w and y <= y0 < y1 <= y + h
                         for x, y, w, h in TILES)
            require(covers == 1, "coordinate cell not covered exactly once")
            cells += 1

    # Reconstruct the coordinates from the widths and a first-gap skyline.
    depth = [0] * WIDTH
    reconstructed = []
    for _, _, w, _ in TILES:
        y = min(depth)
        x = depth.index(y)
        require(AREA % w == 0, "area not divisible by width")
        h = AREA // w
        require(depth[x:x + w] == [y] * w, "skyline gap not rectangular")
        depth[x:x + w] = [y + h] * w
        reconstructed.append((x, y, w, h))
    require(tuple(reconstructed) == TILES, "skyline reconstruction differs")
    require(depth == [HEIGHT] * WIDTH, "skyline did not fill canvas")

    # Primitive integer realization under separate axis normalization.
    primitive = tuple((x, y // 2, w, h // 2) for x, y, w, h in TILES)
    require(all(y % 2 == 0 and h % 2 == 0 for x, y, w, h in TILES),
            "vertical normalization not integral")
    require(gcd(*(w for x, y, w, h in primitive)) == 1, "widths not primitive")
    require(gcd(*(h for x, y, w, h in primitive)) == 1, "heights not primitive")
    require(gcd(primitive[0][2], primitive[11][2]) == 1, "width gcd witness")
    require(gcd(primitive[2][3], primitive[13][3]) == 1, "height gcd witness")
    primitive_collisions = collision_pairs(primitive)
    require(primitive_collisions == [[1, 11], [2, 18]], "primitive collisions differ")
    horizontal_double = tuple((2 * x, y, 2 * w, h) for x, y, w, h in primitive)
    require(collision_pairs(horizontal_double) == [[4, 14]],
            "horizontal factor 2 collision differs")

    return {
        "status": "PASS",
        "tiles": 24,
        "canvas_width": WIDTH,
        "canvas_height": HEIGHT,
        "canvas_area": WIDTH * HEIGHT,
        "tile_area": AREA,
        "all_tiles_nonsquare": True,
        "pair_checks": pair_checks,
        "coordinate_cells_checked": cells,
        "unique_widths": 24,
        "unique_heights": 24,
        "unique_unordered_shapes": 24,
        "aspect_ratio": str(Fraction(WIDTH, HEIGHT)),
        "primitive_canvas": [WIDTH, HEIGHT // 2],
        "primitive_area": AREA // 2,
        "primitive_collisions": primitive_collisions,
        "horizontal_double_collisions": [[4, 14]],
        "minimum_canvas_area_within_affine_class": WIDTH * HEIGHT,
        "minimum_piece_count_externally_conditional":
            "24, conditional on the published exhaustive graph classification",
        "exhaustive_graph_search_replayed_here": False,
    }


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
