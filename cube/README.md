# Perfect Mondrian cubes: 57 and 132 cuboids

Each construction tiles an integer cube with axis-parallel, integer-sided cuboids. All cuboids in a given cube have equal volume, and no two have the same unordered triple of side lengths.

![The two cubes in 3D, with their five regions pulled apart and interval witnesses for all three cut directions](mondrian-cubes-3d.svg)

| Cuboids | Cube side | Equal volume per cuboid | Cuboids spanning opposite faces | Coordinates |
| ---: | ---: | ---: | ---: | --- |
| 57 | 136,936,800 | 45,049,053,315,442,176,000,000 | 8 (all along the height) | [CSV](coordinates57.csv) |
| 132 | 285,405,120,000 | 176,121,083,386,231,087,104,000,000,000,000 | 0 | [CSV](coordinates132.csv) |

Neither tiling has a full plane cut parallel to a cube face. These are verified examples, not minimality or priority claims.

## Why this is not just stretching a 2D partition

A global extrusion of a planar partition extends **every** tile from one face to its opposite face along the **same** axis. All cross-sections perpendicular to that axis then have the same tile pattern. The constructions here use a planar seed **locally**, in a five-region pinwheel, with different orientations and equal-volume slabs added within some regions. There is no common extrusion axis. In the 57-piece example only eight of the cuboids span the height. In the 132-piece example **not even one** cuboid spans opposite faces along any axis.

Neither cube can be assembled by stacking whole slabs with a common boundary plane. This is a separate property: extruding a planar tiling with no full straight seam can also give a cube with no full planar cut, so the no-cut check alone does not rule out extrusion.

## How to read the picture proof

Each colored bar under an axis is the projection of the **interior** of one chosen cuboid onto that axis. For a cut at position `t`, a cuboid blocks the cut when its two endpoints satisfy `lo < t < hi`. In each row the intervals strictly overlap and together cover the open interval from one cube face to the other. Thus every candidate interior plane intersects some cuboid interior. The cuboid IDs, in the order in which their intervals extend the covered range, are:

| Cube | x | y | z |
| --- | --- | --- | --- |
| 57 | 29, 31 | 32, 2, 30 | 1 |
| 132 | 29, 81 | 1, 55 | 2, 30 |

## Verify the coordinates

From the repository root, using Python 3 and its standard library:

```sh
python3 cube/verify.py cube/coordinates57.csv cube/coordinates132.csv
```

The checker confirms positive integer dimensions, cube containment, equal volumes, distinct shapes up to rotation, nonoverlap, complete coverage, the spanning counts, and the absence of full planar cuts. The CSV columns after the tile ID are the lower corner `(x0,y0,z0)` and upper corner `(x1,y1,z1)`.

## Source credit

The regional subdivisions adapt the [24-rectangle planar seed from Victor Tao / platers and contributors](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect), via the normalization of the [24-piece rectangle certificate](../construction/rectangular24_coordinates.csv). The contribution here is the three-dimensional arrangement, not the planar seed.
