# A strictly rectangular perfect Mondrian partition

A **16,128 × 13,200** integer rectangle can be tiled by **24** pairwise noncongruent nonsquare integer rectangles, each of area **8,870,400**.

![Exact 24-piece rectangular partition](figures/rectangular24.svg)

The minimum piece count is 24, using the upstream graph reduction and computer-assisted exclusion through 23. The construction itself is independently checkable with exact integer arithmetic and a Lean 4 proof in the integer-cell model. The global lower bound is not formalized in Lean.

| Parameter | Value |
| --- | ---: |
| Number of tiles | 24 |
| Canvas width | 16,128 |
| Canvas height | 13,200 |
| Area of each tile | 8,870,400 |
| Total area | 212,889,600 |
| Defect | 0 |

## Files and verification

- [Exact coordinates](construction/rectangular24_coordinates.csv)
- [Standalone Python verifier](construction/verify_rectangular24.py)
- [Lean construction theorem](lean/StrictRectangular24.lean)
- [LaTeX report](paper/Strictly_Rectangular_Mondrian_24.tex) and [build instructions](paper/README.md)
- [Minimum-piece computation and scope](minimality/README.md)
- [Verification notes](verification/README.md)

Quick check (Python 3.9+; no dependencies):

```sh
python3 construction/verify_rectangular24.py
```

The verifier tests positive dimensions, equal areas, disjoint interiors, complete coverage, and noncongruence including rotation. It also checks the primitive affine realization and its minimum integer scale product.

For the Lean proof, use Lean 4.19.0 with the Std library and run `lean StrictRectangular24.lean` from the lean directory.

## Meaning of smallest

The 24-piece pattern comes from the 4,435,200-square construction of [platers/mondrian-problem](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052). Dividing its horizontal coordinates by 275 and vertical coordinates by 336 gives the displayed rectangle. Dividing further along the vertical axis produces a 16,128 × 6,600 primitive layout, but creates two pairs of rotated-congruent tiles. The displayed realization minimizes area within this affine pattern, with the smallest feasible integer axis scale product of two.

Extending the canvas-area result to all 24-piece tilings uses the upstream uniqueness classification at 24. No claim is made that the canvas has globally minimum area over all larger piece counts.

A rational unit-square normalization of any perfect integer rectangle preserves distinct widths, even if it creates rotated pairs. The original minimum-search class allows those pairs. Hence the reported exclusion of fewer than 24 tiles applies also to rectangular canvases.

## Attribution

The original combinatorial pattern and graph-search method are credited to [platers and contributors](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052), pinned commit `9d2c7c69972b861fa1f1e8fc67d01ccae348d052`. The rectangular adaptation, proof and verification materials are described in the report; see [NOTICE.md](NOTICE.md). No claim of priority for the original pattern or peer review is made.

The source import includes a regenerated SVG illustration and the editable report. The original binary PDF, PNG and complete checkpoint ZIP are identified by [their SHA-256 hashes](verification/original-artifacts.sha256) but are not in this initial commit.

## Perfect square with a four-way junction

The [four-way-junction section](four-way-junction/README.md) gives a **42-tile perfect integer square in which four rectangles meet at one interior point**.
All tile areas are equal, and all shapes are distinct, including after rotation.
The square has side **10,108,211,097,600,000**.

This establishes that the condition "no four rectangles meet" is an additional restriction on perfect Mondrian tilings.
The section includes exact coordinates, a standalone generator, an independent verifier, and a figure with a magnified junction.
It adapts the 24-tile seed and a 17-tile frame from [platers/mondrian-problem](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052).

**Global minimality remains open.**
Conditional on the upstream classifications through 26 tiles, the minimum tile count for a perfect integer square with a four-way junction lies between **27 and 42**.
The construction is verified here with exact arithmetic; the upstream lower-bound computations were not rerun.

From the repository root:

```sh
python3 four-way-junction/verify.py four-way-junction/cross42.csv
```

## Improved perfect Sophie Taeuber-Arp hexagons

The [hexagon section](hexagon/README.md) now leads with two new exact perfect partitions:

- **153 pieces**, side **220,540,320,000**: six fewer pieces than our previous 159-piece construction.
- **159 pieces**, side **6,875,668,800**: a side 29 times smaller than the previous 199,394,395,200 example, and a canvas area 841 times smaller.

These improve different objectives and establish the constructive upper bounds of 153 pieces and side 6,875,668,800 for the general convex-polyiamond problem.
Both have complete integer coordinate certificates, standalone generators, independent exact verification, and annotated figures.
The section explains their importance, includes a projection theorem giving a conditional 81-piece lower bound for all-parallelogram partitions, and keeps both earlier constructions and their files.
Global minimality of the new examples remains open.

## Other polygonal canvases

The [polygon-partitions section](polygon-partitions/README.md) contains seven exact perfect partitions of triangular, trapezoidal, and pentagonal canvases, with figures, integer-coordinate certificates, construction code, and an independent Python verifier.

The examples include infinite two-piece trapezoidal and irregular pentagonal families, a 49-piece pentagon from the 24-piece Mondrian square, and 25- and 43-piece trapezoids from the 24- and 42-piece seeds. The two-piece triangular example uses a right-triangular canvas. The equilateral triangular-lattice case remains unresolved here; the section states and proves several restrictions. The pentagonal canvases are irregular and use mixed convex polyiamond tile types.

From the repository root, verify all seven certificates with:

```sh
python3 polygon-partitions/verify.py polygon-partitions/partitions.json
```

