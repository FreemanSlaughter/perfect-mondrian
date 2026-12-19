# Lower bounds for perfect parallelogram hexagons

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

## Scope

The results in this note concern regular triangular-lattice hexagons partitioned entirely into parallelograms with integer side lengths, equal areas, and no congruent pair.
They do not give the same lower bounds for partitions using arbitrary convex polyiamonds.
The general convex-polyiamond bounds in Roldan's paper remain at least five pieces and canvas side at least 39.

## Projection theorem

Suppose a regular hexagon of side $N$ has a perfect partition into $k$ integer-sided lattice parallelograms.
Then $k=3r$ for an integer $r$.
Moreover, the parallelograms split into three orientation classes, each of size $r$, and each class projects to a perfect integer-rectangle partition of an $N$-by-$N$ square.
The three projected square partitions have pairwise disjoint sets of unordered rectangle side pairs.

### Proof by lifting

Choose three unit vectors $v_0,v_1,v_2$ at angles 0, 120, and 240 degrees, so $v_0+v_1+v_2=0$.
Refine each parallelogram into unit lozenges.
An oriented lattice edge in direction $v_i$ lifts to the standard coordinate vector $e_i$ in $\mathbb{Z}^3$.
Every lozenge boundary lifts to a closed coordinate-unit-square boundary.
Because the tiled hexagon is a disk, the lift is path-independent on its edge graph, up to translation.

The six outer edge directions are $v_0,-v_2,v_1,-v_0,v_2,-v_1$.
The lifted boundary can therefore be placed at the vertices

$$
(0,0,N),\ (N,0,N),\ (N,0,0),\ (N,N,0),\ (0,N,0),\ (0,N,N).
$$

Every oriented lozenge lifts to a coordinate face with positive coordinate normal.
The unit lozenges belonging to one original parallelogram lift to one flat axis-aligned rectangle whose side lengths are the original two integer side lengths.

Project the lifted surface onto one coordinate plane.
Orient each coordinate plane consistently with its positive coordinate normal.
Faces perpendicular to the omitted axis project to rectangles with positive orientation, and faces of the other two orientations collapse to segments.
The projected outer boundary is the boundary of an $N$-by-$N$ square, with two collapsed sides.
Internal edge contributions cancel.
Consequently the sum of winding numbers of the projected rectangle boundaries is one inside that square and zero outside it.
Since every rectangle contributes nonnegative multiplicity, their interiors are disjoint and they cover the square.

Repeat for the other two coordinate planes.
Each of the three orientation classes therefore gives an integer rectangular partition of an $N$-by-$N$ square.
If the common parallelogram side product is $M$, each projected rectangle has area $M$.
Each class has exactly $r=N^2/M$ members, so $k=3r$.
Congruence of triangular-lattice parallelograms is determined by their unordered side pairs, just as for rectangles.
Thus each projected square is perfect, and any shape repeated between two projected squares would repeat a parallelogram shape in the hexagon.

This proves the theorem.

If $r=1$, the three projected rectangles are all $N$-by-$N$ squares, contradicting the original noncongruence condition.
Thus the projected square partitions are nontrivial.

Conversely, any three perfect integer partitions of the same $N$-by-$N$ square with the same tile count and pairwise disjoint unordered side-pair sets give a perfect hexagon.
Map the squares to the three rhombi meeting at the center of the regular hexagon.
The affine maps preserve the two side lengths and multiply every area by the same factor.
Thus the existence problem for all-parallelogram perfect hexagons is equivalent to finding three such square partitions.

The unit-lozenge/boxed-plane-partition correspondence and the associated orientation counts are classical.
A primary reference is Cohn, Larsen and Propp, The Shape of a Typical Boxed Plane Partition, New York Journal of Mathematics 4 (1998), Section 1, https://nyjm.albany.edu/j/1998/4-10p.pdf.
The projection argument above records the consequence for merged, noncongruent equal-area parallelograms.

## Consequences independent of the Mondrian classifications

The total piece count is divisible by three, and each orientation occurs equally often.
The common area in elementary triangles is $2N^2/r$.
Every lower bound for a perfect integer Mondrian square transfers to each projected square.

At most one projected square can contain a spanning rectangle.
Indeed, a spanning rectangle has dimensions $N$ and $M/N=N/r$, so two projected squares with spanning rectangles would repeat the same unordered side pair.
Hence at least two of the three projected square tilings must have no spanning rectangle.

For general convex-polyiamond perfect partitions, if an equilateral triangular tile of integer side $s$ occurs, then $ks^2=6N^2$.
Since 6 is squarefree, this forces $k=6m^2$ and $s=N/m$ for some positive integer $m$.
This last arithmetic restriction does not require the other tiles to be parallelograms.

## Consequences of the recorded classifications through 26 rectangles

The following deductions use the computer-assisted classifications in the `platers/mondrian-problem` repository, pinned at commit `9d2c7c69972b861fa1f1e8fc67d01ccae348d052`.
Those graph searches are outside Lean and were not independently rerun in this investigation.
The geometric projection theorem above does not depend on those computations.

- No nontrivial perfect square uses fewer than 24 rectangles.
- The normalized 24-rectangle perfect square is unique up to rotation and reflection.
- Every 25-rectangle perfect square has a spanning strip.
- Every 26-rectangle perfect square has a spanning strip; all eight classified patterns have a 24-piece core and two strips.

The first item gives $r\geq24$ and $k\geq72$.
At $r=24$, uniqueness makes the three projected shape sets identical, contrary to global noncongruence.
At $r=25$ or $26$, each projected square contains a spanning tile of dimensions $N$ by $N/r$, again repeating a shape.
Therefore these recorded classifications imply

$$
\boxed{k\geq81\text{ for a perfect hexagon tiled entirely by parallelograms}.}
$$

This does not prove that 81 is attainable and does not prove minimality of the new 153-piece construction.
Irreducible square tilings at 27 rectangles are not classified by the cited work.

Primary repository sources:

- https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/README.md
- https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/Minimum.md
- https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/order25/README.md
- https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/order26/README.md

## General convex-polyiamond bounds

Roldan's paper proves that two, three, and four pairwise noncongruent convex polyiamonds cannot form a perfect regular hexagon, and records exhaustive exclusions through side 38.
Thus, without the parallelogram restriction, the lower bounds are $k\geq5$ and $N\geq39$.
These general exclusions do not prove minimality of the constructions in this repository.

- https://arxiv.org/abs/2612.12915
- https://github.com/ErikaRoldanRoa/sophie-taeuber-arp-problem#since-the-paper
- https://github.com/FreemanSlaughter/perfect-mondrian/tree/main/hexagon
