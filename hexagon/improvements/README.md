# Smaller perfect hexagonal partitions

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

## Results

The previous construction in the repository has 159 parallelograms and regular-hexagon side length 199,394,395,200.
It is not minimal in piece count or in integer side length.
Two separate constructions improve those quantities:

- **Fewer pieces:** 153 parallelograms, side length **220,540,320,000**.
- **Smaller canvas:** 159 parallelograms, side length **6,875,668,800**.

The first construction removes six pieces, with a slightly larger canvas.
The second divides the previous side length by 29 and the canvas area by 841.
The two improvements should not be combined into a nonexistent 153-piece witness at the smaller side.
The original, earlier 159-piece construction had side 797,577,580,800, which is 116 times the new smaller side.

Both new constructions are exact perfect partitions: their tiles are convex parallelograms with integer sides in the triangular lattice, all tile areas are equal, and no two tiles are congruent, including after rotation or reflection.
Both are valid examples for the more general convex-polyiamond problem.
Neither construction is claimed to be globally minimal.

![Two improved constructions](hexagon_improvements_comparison.png)

## Exact certificates

The 153-piece certificate is `hexagon_153_side220540320000.csv`.
Its common tile area is 1,907,373,833,164,800,000,000 elementary triangles.
It contains 51 tiles of each orientation.
All 11,628 unordered tile pairs were checked for interior overlap.

The 159-piece certificate is `hexagon_159_side6875668800.csv`.
Its common tile area is 1,783,955,526,312,960,000 elementary triangles.
It contains 53 tiles of each orientation.
All 12,561 unordered tile pairs were checked for interior overlap.

Every CSV row contains an ID and four cyclically ordered integer vertices.
The coordinate convention is

$$
(x,y)\longmapsto\left(x+\frac{y}{2},\frac{\sqrt{3}}{2}y\right).
$$

The canvas is

$$
H_N=\{(x,y)\in\mathbb{R}^2\mid |x|\leq N,\ |y|\leq N,\ |x+y|\leq N\}.
$$

It has six sides of physical length $N$ and area $6N^2$ elementary triangles.
An elementary triangle has physical area $\sqrt{3}/4$.
The ordinary shoelace sum in the integer coordinate basis therefore directly counts elementary triangles.

Each certificate has coordinate gcd one.
Consequently these particular normalized layouts already use their least integer coordinate scale.
This is a statement about uniform rescaling of each fixed layout, not a proof that a different layout cannot use a smaller canvas.

## Construction from perfect Mondrian squares

Let $A$ and $B$ denote the normalized 24- and 26-piece perfect square partitions used in the previous repository construction.
The generators include their exact seed data, so no download or numerical optimization is required to reproduce either certificate.
The upstream seed source is pinned at [platers/mondrian-problem, commit 9d2c7c69972b861fa1f1e8fc67d01ccae348d052](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect).

All intermediate panels occupy the unit square.
Let $I$ be the one-tile unit-square panel, and let $T(P)$ transpose a panel.
For panels $P,Q$ with respectively $p,q$ tiles, define $J(P,Q)$ by scaling the horizontal coordinates of $P$ by $p/(p+q)$ and those of $Q$ by $q/(p+q)$, then placing the two panels side by side.
The second panel begins at horizontal coordinate $p/(p+q)$.
If the initial tile areas are $1/p$ and $1/q$, every tile in the joined panel has area

$$
\frac{p}{p+q}\frac{1}{p}=\frac{q}{p+q}\frac{1}{q}=\frac{1}{p+q}.
$$

Write $S(P)=J(I,P)$ for adjoining a strip on the left.
Joins preserve equal area and coverage, but may introduce congruent shapes.
The search explicitly rejected such shape collisions, both within a panel and between the three final panels.

### The 153-piece construction

Define

$$
C=S(T(A)),\quad D=S(T(B)).
$$

These panels contain 25 and 27 tiles respectively.
The three 51-tile panels are

$$
\begin{aligned}
P_1&=J(T(C),T(B)),\\
P_2&=J(T(A),T(D)),\\
P_3&=S(T(J(A,T(B)))).
\end{aligned}
$$

Their unordered side-pair sets are pairwise disjoint.
Clearing all coordinate denominators gives $N=220,540,320,000$.

### The smaller 159-piece construction

For this separate construction, define

$$
C=S(T(B)),\quad D=S(T(C)),\quad E=S(A).
$$

These panels contain 27, 28, and 25 tiles respectively.
The three 53-tile panels are

$$
\begin{aligned}
P_1&=J(T(E),T(D)),\\
P_2&=S(T(J(T(A),T(D)))),\\
P_3&=J(T(B),T(C)).
\end{aligned}
$$

Their unordered side-pair sets are again pairwise disjoint.
Clearing all coordinate denominators gives $N=6,875,668,800$.
This is a different rational layout from the previous certificate, not a uniform reduction of that certificate.

### Mapping the panels into a hexagon

In integer triangular-lattice coordinates, put

$$
b_0=(1,0),\quad b_1=(-1,1),\quad b_2=(0,-1).
$$

Map a point $(u,v)$ in the scaled panel $i$ to $u b_i+v b_{i+1}$, with indices modulo three.
The three square images are the three rhombi covering $H_N$.
Each map turns a rectangle into a parallelogram with the same two side lengths and angles $60^\circ$ and $120^\circ$.
All three panels have the same tile count and common area, so all the hexagon tiles have the same area.
Disjoint unordered side-pair sets guarantee noncongruence throughout the hexagon.

## Verification

The generators use rational arithmetic from Python's standard library and write CSV to stdout.
The standalone `verify.py` checker is independent of their seed data, recipes, and join routines.
It uses arbitrary-precision integer arithmetic throughout.
It checks integer vertices, strict convexity, allowed lattice directions, parallelogram identities, canvas containment, equal areas, full total area, and pairwise interior disjointness using the separating-axis criterion.
It separately verifies distinct unordered side pairs and canonical full squared-distance signatures under cyclic permutations and reversal.
The latter test includes reflection congruence.
Containment, disjoint interiors, and equality of the total area imply coverage of the closed hexagon.

The complete reports, including SHA-256 certificate hashes, are in `verification_results.json`.
An additional check using the existing repository's parallelogram verifier also passed for both certificates.
The positive witnesses are independently verified here and do not rely on the upstream minimum or uniqueness computations.

To regenerate and verify with Python 3:

```text
python3 generate_153_side220540320000.py > hexagon_153_side220540320000.csv
python3 generate_159_side6875668800.py > hexagon_159_side6875668800.csv
python3 verify.py hexagon_153_side220540320000.csv hexagon_159_side6875668800.csv
```

The generators must be run without Python's optimization option because their internal construction checks use assertions.
The verifier uses explicit exceptions and remains active under optimization.
Rendering uses `python3 render.py` and requires matplotlib.
No external packages are needed for generation or verification.

## What is known about minimality

Let $k_{\min}$ be the minimum number of pieces in a nontrivial perfect partition of a regular integer triangular-lattice hexagon into arbitrary convex polyiamonds.
Let $N_{\min}$ be the minimum possible side length, allowing any number of pieces.
The published exclusions and the new witnesses give

$$
5\leq k_{\min}\leq153
$$

and

$$
39\leq N_{\min}\leq6,875,668,800.
$$

The two upper bounds come from different constructions.
The lower bound on the piece count comes from the exclusions of two, three, and four pieces in [Roldan's paper](https://arxiv.org/abs/2612.12915).
The lower bound on the side comes from its exhaustive computations through side 38.
Those exclusions were not rerun here.

### A stronger restriction for parallelograms

The proof in `projection_bounds.md` shows that any all-parallelogram perfect hexagon with $k$ tiles has $k=3r$, and induces three perfect $N$-by-$N$ Mondrian square tilings with $r$ rectangles each and mutually disjoint shape sets.
This result applies to arbitrary parallelogram layouts, whether or not they visibly split into three rhombi.
The proof lifts a unit-lozenge refinement to a surface of coordinate squares in three dimensions and projects one face orientation at a time.
The unit-lozenge/cube correspondence is classical; see [Cohn, Larsen and Propp](https://nyjm.albany.edu/j/1998/4-10p.pdf).
The merged-parallelogram consequence is the deduction proved in the accompanying note.

The pinned upstream repository records no nontrivial perfect square below 24 rectangles, a unique normalized 24-rectangle pattern, and spanning strips in every 25- and 26-rectangle pattern.
Those classifications exclude $r\leq26$ here: uniqueness repeats the shape set at 24, and spanning strips repeat the shape $N\times(N/r)$ at 25 or 26.
The case $r=1$ also repeats the same square shape three times.
Let $k_{\mathrm{parallelogram}}$ denote the minimum number of pieces among all-parallelogram perfect hexagon partitions.
Then, conditional on the correctness of those computer-assisted classifications,

$$
81\leq k_{\mathrm{parallelogram}}\leq153,\quad 3\mid k_{\mathrm{parallelogram}}.
$$

The upstream exclusion searches are outside Lean and were not rerun in this investigation.
This conditional lower bound does not apply when non-parallelogram convex polyiamonds are allowed.

## Search scope

The constructive search used exact rational joins, transpositions, and strip extensions of the 24- and 26-piece seeds, followed by pairwise disjointness tests on shape sets and denominator comparisons.
A bounded extension included independent 30-, 37-, and 39-piece seeds and upstream catalogue entries with at most 53 pieces.
It found no better witnesses than the two reported here.
In particular, the three independent 42-piece catalogue panels shared shapes, so they did not give an immediate 126-piece construction.
This bounded search is not a classification of all square tilings or all hexagon partitions.
No minimality theorem follows from its failure to find another witness.

## Primary sources and provenance

- [Previous hexagonal constructions and certificates](https://github.com/FreemanSlaughter/perfect-mondrian/tree/main/hexagon).
- [Pinned perfect-square seeds and classification overview](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/README.md).
- [Twenty-four-rectangle classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/Minimum.md).
- [Twenty-five-rectangle classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/order25/README.md).
- [Twenty-six-rectangle classification](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/order26/README.md).
- [Erika Roldan, The Sophie Taeuber-Arp Problem](https://arxiv.org/abs/2612.12915).
- [Roldan's follow-up repository](https://github.com/ErikaRoldanRoa/sophie-taeuber-arp-problem).
- [Henry Cohn, Michael Larsen and James Propp, The Shape of a Typical Boxed Plane Partition](https://nyjm.albany.edu/j/1998/4-10p.pdf).
