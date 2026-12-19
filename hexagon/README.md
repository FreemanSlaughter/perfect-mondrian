# Perfect Sophie Taeuber-Arp hexagons

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The constructions below improve two different measures: the number of pieces and the integer side length.
Each partition uses equal-area triangular-lattice parallelograms, with no congruences even after rotation or reflection.
Both upper bounds are witnessed by exact vertex certificates. Earlier examples and their figures are retained below.

## 126 pieces: 27 fewer tiles

![Exact diagram of the new 126-piece perfect lattice hexagon, with 27 fewer pieces than the previous best](side-1996131020083200/hexagon-126-annotated.svg)

A regular hexagon of side **1,996,131,020,083,200** has a perfect partition into **126 parallelograms**: three rhombi with 42 tiles each. The three rhombi come from square tilings with disjoint shape inventories, using Mia Müßig’s construction and two hidden-block boards from Victor Tao’s catalogue. Transposing only the 27-tile block of one square gives the integer layout used here.

This improves the repository’s piece-count bound from **153 to 126**. It does **not** improve the smallest-side witness, **6,875,668,800**, or establish minimality. The exact verifier checked all **7,875** unordered pairs for interior disjointness, and verified equal areas, coverage, and noncongruence.

- [Exact integer vertices](side-1996131020083200/hexagon-126.csv)
- [Reproduction steps and source credits](side-1996131020083200/README.md)
- [Independent verifier](improvements/verify.py) and [exact verification report](side-1996131020083200/verification.json)
- [SVG renderer](side-1996131020083200/render-annotated.py)

From the repository root:

```text
python3 hexagon/improvements/verify.py hexagon/side-1996131020083200/hexagon-126.csv
```

## 153 pieces: fewer pieces

A regular hexagon of side **220,540,320,000** has a perfect partition into **153 parallelograms**, with 51 of each orientation.
This was the previous fewest-piece example and improved the earlier upper bound of 159 by **six pieces**.
Its canvas is slightly larger than the previous side-199,394,395,200 example; the separate construction in the next section improves the side length.

![Exact perfect hexagon with 153 noncongruent equal-area parallelograms](improvements/hexagon_153_side220540320000.svg)

- [Exact integer vertices](improvements/hexagon_153_side220540320000.csv)
- [Standalone generator](improvements/generate_153_side220540320000.py)
- [Independent verifier](improvements/verify.py) and [exact verification results](improvements/verification_results.json)
- [PNG figure](improvements/hexagon_153_side220540320000.png)

Each tile has area **1,907,373,833,164,800,000,000** elementary triangles.
The verifier checked all **11,628** unordered tile pairs, as well as equal areas, complete coverage, lattice containment, and noncongruence including reflections.

## 159 pieces: a 29-fold smaller side

A regular hexagon of side **6,875,668,800** has a perfect partition into **159 parallelograms**, with 53 of each orientation.
This is the smallest integer side among the examples in this repository.
Its side is **29 times smaller** than the previous side 199,394,395,200, and its canvas area is **841 times smaller**.
Relative to the original side 797,577,580,800, the side is reduced by a factor of **116**.

![Exact perfect hexagon with 159 pieces and integer side 6,875,668,800](improvements/hexagon_159_side6875668800.svg)

- [Exact integer vertices](improvements/hexagon_159_side6875668800.csv)
- [Standalone generator](improvements/generate_159_side6875668800.py)
- [Independent verifier](improvements/verify.py) and [exact verification results](improvements/verification_results.json)
- [PNG figure](improvements/hexagon_159_side6875668800.png)

Each tile has area **1,783,955,526,312,960,000** elementary triangles.
The verifier checked all **12,561** unordered tile pairs and the same exact geometric conditions as above.
This is a different rational layout, not a uniform rescaling of the previous certificate.
Both of those certificates have coordinate gcd one, so these particular layouts already use their least integer coordinate scale.

## Why these improvements matter

The 126-piece and small-side witnesses show that the earlier 159-piece layouts were **not minimal in either piece count or integer side length**.
They give the constructive upper bounds

$$
k_{\min}\leq126,\quad N_{\min}\leq6,875,668,800
$$

for the general Sophie Taeuber-Arp problem, which permits arbitrary convex polyiamonds.
The two upper bounds come from different constructions.
Combined with the exclusions in [Roldan's paper](https://arxiv.org/abs/2612.12915), they give

$$
5\leq k_{\min}\leq126,\quad39\leq N_{\min}\leq6,875,668,800.
$$

**Global minimality remains open for both measures.**
The positive constructions and their verification are independent of the upstream minimum-piece computations.

The accompanying [projection theorem and lower-bound note](improvements/projection_bounds.md) also connects every all-parallelogram perfect hexagon to three perfect Mondrian square partitions with mutually disjoint shape sets.
This applies to arbitrary parallelogram layouts, not just the three-rhombus construction used here.
In particular, the number of parallelograms is divisible by three.
Conditional on the cited upstream computer-assisted classifications through 26 rectangles, the minimum number of pieces among all-parallelogram perfect hexagons satisfies

$$
81\leq k_{\mathrm{parallelogram}}\leq126.
$$

Those upstream exclusion searches are outside Lean and were not rerun here.
The 81-piece lower bound concerns parallelogram-only partitions and does not apply to arbitrary convex polyiamonds.

The [report on the two earlier improvements](improvements/README.md) gives the exact join-and-strip recipes, source attribution, proof scope, and search limitations.
A [comparison figure](improvements/hexagon_improvements_comparison.svg) shows the 153-piece and smallest-side examples together.

## Reproduce the two earlier improvements

From the repository root, verify both certificates with Python 3:

```text
python3 hexagon/improvements/verify.py hexagon/improvements/hexagon_153_side220540320000.csv hexagon/improvements/hexagon_159_side6875668800.csv
```

The two generators are standalone and require only Python's standard library.
For example:

```text
python3 hexagon/improvements/generate_153_side220540320000.py > rebuilt153.csv
python3 hexagon/improvements/generate_159_side6875668800.py > rebuilt159.csv
python3 hexagon/improvements/verify.py rebuilt153.csv rebuilt159.csv
```

The [renderer](improvements/render.py) reproduces the PNG and SVG figures using matplotlib.
The generators use the pinned 24- and 26-piece perfect square seeds already used in the earlier constructions below.

## Earlier 159-piece construction: side 199,394,395,200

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
