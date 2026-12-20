# A perfect Mondrian square with a four-way junction

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

## Answer and scope

Four rectangles can meet at a single interior point in a perfect Mondrian square, even when every side length is an integer and no two rectangles are congruent, including after rotation.
This note gives an exact construction with **42 rectangles**.
It does not establish the global minimum.

Conditional on the recorded upstream classifications through 26 rectangles, the minimum number $k_{\times}$ of tiles in such a perfect integer square satisfies

$$
\boxed{27 \leq k_{\times} \leq 42.}
$$

The upper bound is established by the independently verified coordinate certificate supplied here.
The lower bound depends on computer-assisted exclusions outside Lean, which were not rerun for this investigation.

The word "smallest" can also refer to the square side rather than the number of tiles.
The construction below has primitive side $10,108,211,097,600,000$, but no claim of minimum side over all layouts is made.

![Exact construction and junction detail](cross42.png)

## Files

- [Exact integer coordinates](cross42.csv).
- [Standalone construction generator](generate_cross42.py).
- [Independent verifier](verify.py) and [recorded verification results](verification_results.json).
- [PNG figure](cross42.png), [SVG figure](cross42.svg), and [figure renderer](render.py).

## Exact witness

The square side is

$$
N=10\,108\,211\,097\,600\,000.
$$

Every tile has area

$$
\frac{N^2}{42}=2\,432\,760\,276\,039\,138\,017\,280\,000\,000\,000.
$$

The four-way junction is

$$
P=(2\,473\,955\,979\,264\,000,\ 7\,229\,999\,700\,000\,000).
$$

Equivalently, in the unit square,

$$
\frac{P}{N}=\left(\frac{5929}{24225},\frac{40375}{56448}\right).
$$

Tiles **12, 13, 35, and 39** share this point.
With $x$ increasing rightward and $y$ upward, their quadrants at $P$ are northwest, northeast, southeast, and southwest, respectively.
The plot uses this Cartesian convention.
Using the upstream top-left convention instead reflects the entire drawing vertically and changes none of its properties.

The four incident width-height pairs, normalized by $N$, are:

- Tile 12: $(1344/8075,\ 8075/56448)$.
- Tile 13: $(5376/8075,\ 8075/225792)$.
- Tile 35: $(344064/2220625,\ 2220625/14450688)$.
- Tile 39: $(21504/201875,\ 201875/903168)$.

Each product is exactly $1/42$.
These are four distinct shapes, and the independent checker establishes distinctness of all 42 shapes.

## Construction: align two exact boundary cuts

The construction keeps the 17 outside rectangles of the upstream [25-tile-opening frame](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/inset25.csv).
Its rectangular opening, in normalized coordinates, is

$$
R=\left[\frac{1897}{24225},\frac{1897}{24225}+\frac{1344}{1615}\right]\times\left[0,\frac{40375}{56448}\right].
$$

The opening has area

$$
\frac{1344}{1615}\frac{40375}{56448}=\frac{25}{42}.
$$

It therefore needs 25 tiles of area $1/42$.

Start with the normalized [24-tile perfect square](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/solution24.csv).
Transpose it, reflect it horizontally, multiply every horizontal coordinate and width by $24/25$, and append a strip of width $1/25$ on the right.
This gives a 25-tile unit-square filling with equal tile areas $1/25$.
Stretch it horizontally and vertically to fill $R$.
All inserted tile areas become $(25/42)(1/25)=1/42$.

The key alignment occurs on the upper boundary of $R$ in the Cartesian convention used here.
Two outside rectangles meet exactly one fifth of the opening width from its left edge.
The transformed 24-tile core has a boundary cut at $5/24$.
The strip operation sends it to

$$
\frac{24}{25}\frac{5}{24}=\frac{1}{5}.
$$

The two inserted rectangles therefore meet at the same boundary point as the two outside rectangles.
The resulting point is

$$
\left(\frac{1897}{24225}+\frac{1}{5}\frac{1344}{1615},\frac{40375}{56448}\right)=\left(\frac{5929}{24225},\frac{40375}{56448}\right).
$$

All coordinates are rational.
Clearing their denominators produces the displayed integer side $N$.
The final coordinate gcd is one, so this particular normalized layout cannot be uniformly reduced to a smaller integer square.
The affine fitting step could in principle create congruent tiles, so the full certificate is checked afterward rather than relying on preservation of noncongruence under stretching.

## Independent verification and reproduction

The file `cross42.csv` lists all 42 rectangles as `id,x,y,width,height`.
The standalone generator embeds the exact seed and frame data and needs no network access.

From this directory, run with Python 3.9 or later:

```text
python3 generate_cross42.py > regenerated.csv
python3 verify.py cross42.csv regenerated.csv
```

Both programs use only Python's standard library.
The independent verifier does not import the generator or its source data.
It checks positive integer dimensions, containment in the square, equal areas, all 861 unordered tile pairs for interior disjointness, and all unordered side pairs for noncongruence including rotation.
It checks that the total tile area is exactly $N^2$.
Together with containment and disjoint interiors, this proves complete coverage.
It then collects the exact tile corners and verifies that one interior point has four incident corners occupying the four different quadrants.
There is exactly one four-way junction in this certificate.

The complete result and certificate hash are in `verification_results.json`.
Rendering uses `python3 render.py` and requires matplotlib.
The picture is illustrative; the integer certificate and verifier supply the exact geometry.

## Why 26 or fewer tiles are excluded conditionally

The upstream [minimum classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/Minimum.md) records that no nontrivial perfect integer square has fewer than 24 tiles and that the 24-tile pattern is unique up to symmetry and scale.
An exact corner scan of that pattern finds no four-way junction.
This property is unchanged by reflection, rotation, scaling, or an invertible axis stretch.

The [25-tile classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/order25/README.md) makes every such square a 24-tile core plus a boundary strip.
The [26-tile classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/order26/README.md) makes every such square a 24-tile core plus two strips.

Adding a boundary strip cannot create a four-way junction.
At any one point in the relative interior of its contact edge, the strip meets at most two rectangles on the other side, so at most three tiles meet.
The contact-edge endpoints lie on the outer boundary.
Existing interior junctions are unchanged by the preceding affine stretch.

Consequently, the classified 25- and 26-tile patterns also have no four-way junction.
This proves the conditional lower bound $k_{\times} \geq 27$.
The upstream [graph reduction](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/layouts/Layouts.md) explicitly includes four-way junctions, so this deduction is not using exclusions restricted to layouts without crossings.

The classification also describes every reducible 27-tile square as three strips around the 24-tile core.
Thus any 27-tile crossing example would have to be irreducible.
The irreducible 27-tile case is not excluded by the cited results.

## A narrower minimum statement

The upstream [frame classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/extensions/frames/README.md) gives a computer-assisted minimum of 42 tiles for a perfect square that contains a proper rectangular block and has no spanning tile.
Our example satisfies both requirements, so it attains that conditional subclass minimum while also having a crossing.
This does not prove a global minimum for crossings.
A smaller irreducible crossing example has not been excluded, and adding a spanning strip to a hypothetical smaller example would produce a reducible crossing example.

## If equal areas are not required

For the ordinary noncongruent-rectangle problem without perfection, four total tiles suffice.
On a $5\times5$ square, cut at $x=1$ and $y=2$.
The four shapes are $1\times2$, $4\times2$, $1\times3$, and $4\times3$.
They are pairwise noncongruent and meet at $(1,2)$.
Four is trivially the least possible tile count for four tiles to meet.

The smallest possible canvas in that unequal-area problem is instead $4\times4$, using five tiles.
Use the rectangles $(x,y,w,h)$ given by $(0,0,1,4)$, $(1,0,1,1)$, $(2,0,2,1)$, $(1,1,1,3)$, and $(2,1,2,3)$.
Four of them meet at $(2,1)$, and all five shapes are distinct.
A square of side at most three cannot work because four distinct positive-integer rectangle shapes have total area at least $1+2+3+4=10>9$.
These unequal-area examples do not satisfy the perfect conditions of the main construction.

## Search scope and attribution

All upstream data and classification links are pinned at commit `9d2c7c69972b861fa1f1e8fc67d01ccae348d052` of `platers/mondrian-problem`.
The new construction changes the filling of an existing frame.
The search checked 32 placements of a 25-tile filling in the first frame and 128 analogous 27-tile fillings in the second frame.
Only the displayed placement produced a crossing in that bounded search.
The supplied upstream frames, the 24- and 26-tile seeds, and the 27 irreducible catalogue entries were also scanned for exact four-corner coincidences.
This finite investigation does not classify all perfect square tilings and does not establish a global priority claim.

The construction demonstrates that the condition "no four rectangles meet at one point" is an additional restriction, not a consequence of equal area, integer side lengths, and noncongruence.
