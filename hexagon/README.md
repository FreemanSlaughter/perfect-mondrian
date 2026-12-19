# Perfect Sophie Taeuber-Arp hexagons

## Smaller 159-piece construction

A regular triangular-lattice hexagon of side **199,394,395,200** lattice edges
has a perfect partition into **159** parallelograms. This is a different layout
with one quarter the side length of the original witness below. It proves
existence and improves the upper bound on the minimum side length; **it does
not prove minimality**.

![Annotated exact 159-piece hexagon](side-199394395200/perfect-hexagon-annotated.svg)

- [Exact integer vertices](side-199394395200/vertices.csv)
- [Generator](side-199394395200/generate.py), [independent verifier](side-199394395200/verify.py), and [SVG renderer](side-199394395200/render.py)

From the repository root, run:

```sh
python3 hexagon/side-199394395200/verify.py hexagon/side-199394395200/vertices.csv
python3 hexagon/side-199394395200/generate.py > rebuilt.csv
cmp hexagon/side-199394395200/vertices.csv rebuilt.csv
```

The generator starts with Victor Tao's 24- and 26-piece perfect Mondrian
seed squares. It combines stretched copies and strips into three 53-piece
square tilings, then maps them onto the three rhombi of the hexagon.
Each piece has area **1,500,306,597,629,199,360,000** unit triangles.
The verifier checks all **12,561** pairs for interior disjointness, checks
shape uniqueness and lattice containment, and proves coverage by total area.

## Original 159-piece construction

Side length: **797,577,580,800** lattice edges. Construction by Freeman
Slaughter, using Victor Tao's 24- and 26-piece perfect Mondrian squares
and a rectangular stretch-and-strip extension. This certifies existence,
not minimality of the side length or piece count.

![159-piece perfect hexagon](hexagon.svg)

The regular hexagon is split into three 60° rhombi. Each is tiled by the
axial image of a perfect square assembled from two rectangular blocks.
The blocks have tile counts (26, 27), (24, 29), and (24, 29), respectively.
Within each block the generator stretches one of the seed or extended
patterns so the block width is proportional to its piece count. Every
tile therefore has the same area across all three rhombi.

- vertices.csv contains the exact signed integer coordinates, four cyclically
  ordered vertices for each parallelogram. The basis vectors make a 60° angle.
- verify.py checks the CSV without using the generator or seed squares.
- generate.py reconstructs the CSV from the two seed skylines.
- hexagon.svg is a rendering; the exact certificate is the CSV.

Run with Python 3 (standard library only):

    python3 verify.py vertices.csv

To rebuild and compare:

    python3 generate.py > regenerated.csv
    python3 verify.py regenerated.csv

The hexagon is given by |x|, |y|, |x+y| ≤ 797,577,580,800.
Shoelace double area in axial coordinates counts unit triangles. The
verifier checks containment, area, shape, and disjoint interiors; since the
closed tiles have the same total area as the hexagon, they cover it.
For these 60°/120° parallelograms, congruence is determined by the unordered
pair of side lengths.

Seed data: https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect
Original announcement: https://x.com/IsomorphismThm/status/2133582934666059871
Roldán's follow-up: https://github.com/ErikaRoldanRoa/sophie-taeuber-arp-problem#since-the-paper
