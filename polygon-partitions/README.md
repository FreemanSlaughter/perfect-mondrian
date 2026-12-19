# Exact perfect partitions beyond rectangles and hexagons

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

## Definition and scope

The existing perfect hexagon is a regular hexagonal canvas partitioned into parallelograms.
The direct triangular-lattice analogue permits convex polyiamond pieces: convex unions of elementary equilateral lattice triangles, with three, four, five, or six genuine sides.
All pieces have equal area and are pairwise noncongruent, including reflections and rotations.
Every boundary edge follows a triangular-lattice direction and has a positive integer Euclidean length.
The number of sides of a tile need not equal the number of sides of the canvas.
This is the tile class used in Roldan's Sophie Taeuber-Arp problem.

This package contains seven exact examples.
Six use the triangular lattice.
The seventh uses an ordinary 6-8-10 right-triangular canvas and integer-sided triangular pieces, and is explicitly a different geometric setting from an equilateral triangular-lattice canvas.
No solution of the equilateral triangular-canvas problem, or the earlier square-canvas integer-triangle problem, is claimed.
The pentagonal canvases here are irregular, not regular pentagons.
No priority or global minimum-canvas claim is made.

## Figures and files

![Three exact two-piece perfect partitions](perfect_polygon_examples.png)

![Perfect 49-piece pentagonal canvas](perfect_pentagon49.png)

- [Exact coordinate certificates for all seven examples](partitions.json)
- [Independent standard-library verifier](verify.py)
- [Mondrian-seed construction generator](generate_seed_extensions.py)
- [Pentagonal boundary-angle obstruction](pentagon_obstruction.md)
- [Figure-generation code](render.py)
- [Recorded exact verification results](verification-results.json)

The first figure includes a right-triangular canvas, a trapezoidal canvas, and an irregular pentagonal canvas.
The second figure contains 48 parallelograms and one equilateral triangle.

## Reproduce the verification

From the repository root, run Python 3 with its standard library:

    python3 polygon-partitions/verify.py polygon-partitions/partitions.json

From inside this directory, the equivalent command is `python3 verify.py partitions.json`.
Run without Python's `-O` or `-OO` optimization flags, which disable assertion checks.

The verifier reads only the vertex certificates.
It independently checks integer Euclidean side lengths, genuine convex corners, positive equal areas, containment, pairwise disjoint interiors, exact coverage, and noncongruence under all Euclidean isometries.
For the last condition it compares complete squared-distance matrices, allowing cyclic relabeling and reflection of each polygon.
It does not call the seed generator.

To rebuild the three large examples from their Mondrian seeds, run from the repository root:

    python3 polygon-partitions/generate_seed_extensions.py

The generator checks its constructions and writes `trapezoid25_from_mondrian.json`, `pentagon49_from_mondrian.json`, and `trapezoid43_from_mondrian.json` next to itself.
Those individual construction records have a different schema from the combined `partitions.json` certificate used by the independent verifier.
The published combined certificate already includes all three large examples and the four small examples.

To regenerate the two figures, install Matplotlib in your Python environment and run:

    python3 polygon-partitions/render.py

Only figure generation requires Matplotlib.
Verification and construction generation require no third-party dependencies.

## Coordinates and area units

For triangular-lattice records, an integer coordinate pair (x,y) represents the Euclidean point (x+y/2, sqrt(3)*y/2).
The squared length of a displacement (x,y) is x^2+xy+y^2.
Every edge in these records satisfies x=0, y=0, or x+y=0, so its Euclidean length is an integer.
The signed axial shoelace double area D counts elementary equilateral triangles.
The physical area is D*sqrt(3)/4.
In the Cartesian record, the physical area is instead D/2.

## Small examples and infinite families

### An integer-sided right triangle with two triangular pieces

The canvas vertices are (0,0), (6,0), and (0,8) in ordinary Cartesian coordinates.
Join (0,0) to the hypotenuse midpoint (3,4).
The pieces have side triples (5,5,6) and (5,5,8), and both have area 12.
They are noncongruent.
This generalizes to every Pythagorean triple (u,v,w): double the triangle and split along the median to obtain equal-area pieces (w,w,2u) and (w,w,2v).
The right-triangular canvas is not equilateral, and the pieces do not follow the triangular-lattice direction restriction.

### A lattice trapezoid with two trapezoidal pieces

The canvas is [(0,0),(7,0),(1,6),(0,6)] in axial coordinates.
Cut at y=2.
The lower trapezoid has side lengths (7,2,5,2), and the upper has (5,4,1,4).
Each has 24 elementary triangles, hence area 6*sqrt(3).
Both pieces are isosceles trapezoids, and their different side multisets prove noncongruence.
The construction comes from 1^2+7^2=2*5^2.
More generally, three integer squares a^2<b^2<c^2 in arithmetic progression produce two stacked equal-area isosceles lattice trapezoids, with successive base lengths a,b,c.
Fixing a=1 gives the Pell equation c^2-2b^2=-1.
Its nontrivial solutions (b,c)=(5,7),(29,41),(169,239), and so on give an infinite family.

### A lattice pentagon with two quadrilateral pieces

The canvas is [(0,0),(8,0),(8,3),(4,7),(0,7)].
The cut y=3 gives the parallelogram [(0,0),(8,0),(8,3),(0,3)] and the isosceles trapezoid [(0,3),(8,3),(4,7),(0,7)].
Their side lengths are (8,3,8,3) and (8,4,4,4), respectively.
Both have 48 elementary triangles, hence area 12*sqrt(3).
The canvas side lengths are (8,3,4,4,7).

This also has an infinite family.
Choose integers m>n>=1, and put c=2m^2, a=2mn, and p=m^2-n^2.
Use a c-by-p parallelogram below an isosceles trapezoid with bases c,a and legs c-a.
Their elementary-triangle areas agree because 2cp=c^2-a^2.
The convex pentagonal canvas is [(0,0),(c,0),(c,p),(a,p+c-a),(0,p+c-a)].
All boundary lengths are integers, and the two pieces are noncongruent because one is a parallelogram and the other is not.
The numerical example takes (m,n)=(2,1).

### A lattice pentagon with two convex polyiamond pieces

The canvas is [(0,0),(5,0),(5,3),(1,7),(0,7)].
The cut x=2 gives a pentagon [(0,0),(2,0),(2,6),(1,7),(0,7)] and a trapezoid [(2,0),(5,0),(5,3),(2,6)].
Their side lengths are respectively (2,6,1,1,7) and (3,3,3,6).
Both have 27 elementary triangles, hence area 27*sqrt(3)/4.
Different numbers of genuine sides prove noncongruence.
Two pieces are the minimum possible for a nontrivial partition, but no smallest-canvas claim is made.

## Transferring a perfect Mondrian square

Let a perfect square of side L have 2r rectangular pieces, each of area L^2/(2r).
All transformed coordinates in this section are interpreted in the triangular-lattice basis.
The integer diagonal affine maps used below send each seed rectangle to a parallelogram with integer side lengths.
Its axial area is the determinant of the affine map times the original rectangle area.
Possible rotated congruences must still be checked after an anisotropic stretch.

### A trapezoid with 2r+1 pieces

Apply (x,y) -> (x,r*y) to the square and append the equilateral triangle [(0,rL),(L,rL),(0,(r+1)L)].
Every transformed rectangle has axial area L^2/2, equal to that of the appended triangle.
The canvas is [(0,0),(L,0),(L,rL),(0,(r+1)L)].
This construction works for both supplied seeds after exact noncongruence checks.

For Victor Tao's 24-piece square, L=4,435,200 and r=12, giving 25 pieces.
The common area is L^2 elementary triangles.
For Ho Kim's original 42-piece square, L=1,366,041,600 and r=21, giving 43 pieces.
The common area is again L^2 elementary triangles.

### A pentagon with 49 pieces

Use the 24-piece square with side d=4,435,200.
The two transformed copies are F1(x,y)=(169x,12y) and F2(x,y)=(156x,12d+13y).
Append the equilateral triangle [(156d,12d),(169d,12d),(156d,25d)].
The pentagonal canvas is [(0,0),(169d,0),(169d,12d),(156d,25d),(0,25d)].
It contains 48 parallelograms and one equilateral triangle.
Both transformations have determinant 2028, so each parallelogram has axial area 2028*d^2/24=169*d^2/2.
The triangle has the same axial area.
The common elementary-triangle area is 169*d^2=3,324,398,837,760,000.

Every original seed side length has 13-adic valuation zero.
In the first block, side lengths have valuations 2 and 0, from the multipliers 169 and 12.
In the second block, both have valuation 1, from the multipliers 156 and 13.
Thus no side length from one block equals a side length from the other.
Within-block rotated congruences are excluded by the exact verifier.
The 96 length parameters, two adjacent side lengths for each parallelogram, are all distinct.

The analogous 85-piece formula using the original 42-piece seed introduces repeated shapes and is deliberately not included as a certificate.
Area preservation alone is insufficient to prove perfection.

## Why equilateral triangular canvases are harder

### Two and three pieces are impossible

With two pieces, a lattice-direction cut isolates an equilateral triangle of integer side s, and equal areas would require N^2=2s^2.
With three pieces and a full straight cut, the isolated equilateral region contains either one or two pieces, giving 3s^2=N^2 or 3s^2=2N^2.
None of these equations has positive integer solutions.

Otherwise three convex pieces meet at an interior three-way junction, where all angles are 120 degrees.
For positive a,b,c with a+b+c=N, the three corner trapezoid areas are a^2+2ab, b^2+2bc, and c^2+2ca in elementary triangles.
Cyclically relabel so a is maximal.
If a>b, equality of the first two areas gives (a-b)(a+b)=2b(c-a), with a positive left side and a nonpositive right side.
Hence a=b, and equality then gives c=a.
The pieces are congruent.
Thus a perfect equilateral triangular polyiamond partition would require at least four pieces.

### Orientation imbalance

Let delta(P) be the number of upward elementary triangles minus the number of downward elementary triangles in a polyiamond P.
The upward equilateral canvas of side N has imbalance N.
Parallelograms and centrally symmetric hexagons have imbalance zero.

A convex polyiamond can be represented by an axial bounding parallelogram of dimensions w,h with opposite equilateral corners of sides l,u removed, where 0<=l,u<=min(w,h).
Its area is A=2wh-l^2-u^2, and its imbalance is u-l.
Therefore A-delta(P)^2=2(wh-l^2-u^2+lu)>=0, because l^2+u^2-lu<=min(w,h)^2<=wh.
For positive-area polygons, equality holds only for an equilateral triangle.

If a perfect triangular partition has k pieces and r of them have nonzero imbalance, then N^2=kA and the imbalances sum to N.
Perfection permits at most one equilateral triangle.
Except for the trivial one-piece case, this gives N<r*sqrt(A), hence r>sqrt(k).
In particular, a perfect parallelogram core with only one exceptional triangle cannot fill an equilateral triangular canvas.
If any triangular tile occurs, its side s gives N^2=k*s^2, so k must be an integer square.

Finite exact-cover searches found no equilateral triangular example in the tested cases.
Some cases timed out, so no exhaustive upper-side exclusion is claimed.
The general existence question remains unresolved by this work.

## Other structural restrictions

The companion pentagon_obstruction.md proves that a convex lattice pentagon cannot have a nontrivial dissection into convex lattice pentagons only.
The proof is a boundary-angle count and requires neither equal areas nor noncongruence.
More generally, in a nontrivial partition, if B_j counts j-sided tiles owning a positive-length boundary arc of an n-sided convex lattice canvas, then 2 B_3+B_4-B_6>=6-n.

A convex polygon tiled entirely by parallelograms must be centrally symmetric.
Indeed, sum the oriented tile boundaries, grouping segments by direction.
Every parallelogram has equal lengths in opposite directions, and all internal segments cancel.
The convex outer boundary must therefore have equal opposite parallel sides.
Thus a triangular or pentagonal canvas requires a non-parallelogram tile.

Convex polygons in the three triangular-lattice directions have at most six genuine sides.
A regular pentagon is not in this model, because its angles are 108 degrees.
Statements about irregular lattice pentagons do not resolve a regular-pentagon problem with unrestricted tile directions.

## Sources and attribution

The triangular-lattice problem definition is Erika Roldan's: https://arxiv.org/abs/2612.12915.
The 24-piece rectangular seed is credited to Victor Tao and the platers repository, pinned at https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect.
The original 42-piece seed is Ho Kim's exact certificate: https://github.com/skyho0526/perfect-mondrian-partition/blob/17e4caa35884f07043b6e4f767c47334f754e091/PerfectMondrian/Final.lean.
The existing hexagonal construction is recorded in the [hexagon section](../hexagon/README.md).
The seed transformations, small coordinate examples, and elementary obstructions here are supplied with exact checks or proofs.
