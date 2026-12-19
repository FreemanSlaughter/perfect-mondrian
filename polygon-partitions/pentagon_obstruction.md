# A boundary-angle obstruction for pentagonal polyiamonds

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Work with strictly convex polygons whose edges lie in the three directions of the triangular lattice.
Collinear boundary subdivision points are not counted as polygon vertices.
Every interior angle is 60 or 120 degrees.
A pentagon therefore has exactly one 60-degree angle and four 120-degree angles.

## Proposition

A convex triangular-lattice pentagon has no nontrivial finite dissection into convex triangular-lattice pentagons.
The conclusion holds without equal-area or noncongruence requirements.

## Proof

Traverse the canvas boundary and label each open boundary arc by the tile that owns it.
Merge adjacent arcs with the same label.
Let r be the number of transitions in the resulting cyclic word, and let b be the number of distinct labels in that word.
For a nontrivial convex partition the word is not constant: one convex tile containing the whole canvas boundary would contain the whole canvas.
Consequently r ≥ b.

At a transition in the interior of a straight canvas side, the angles of the incident tiles sum to 180 degrees.
The only possibilities are 60+120 or 60+60+60.
In either case at least one of the two tiles owning the boundary arcs has a 60-degree corner at that transition.
At a transition at a 120-degree canvas corner, the two boundary-arc tiles both have 60-degree corners.
The unique 60-degree canvas corner cannot be a transition, because every tile angle is at least 60 degrees.
It supplies one further 60-degree corner belonging to a boundary-arc tile.

Choosing one acute angle at each transition and the additional one at the acute canvas corner yields at least r+1 distinct acute angle incidences among the b boundary-arc tiles.
Each such tile has exactly one acute angle.
Thus b ≥ r + 1 ≥ b + 1, a contradiction.

This is an elementary proof for the three-direction lattice setting.
It does not claim impossibility for arbitrary convex pentagons with unrestricted angles.

## Mixed tile types permit perfect pentagonal canvases

The exact two-piece example `lattice_pentagon_2` in [partitions.json](partitions.json) uses one pentagon and one trapezoid.
Both have integer Euclidean side lengths and area 27*sqrt(3)/4.
They are noncongruent because they have different numbers of sides.

## Further direct consequences

The same boundary argument excludes a nontrivial convex triangular-lattice triangle or quadrilateral tiled only by pentagons, because those canvases also have acute corners.
A regular pentagon is not a triangular-lattice polygon, because its 108-degree angles are not multiples of 60 degrees.
Every strictly convex triangular-lattice polygon has at most six sides, since each exterior turn is at least 60 degrees.

## Boundary restriction for arbitrary convex polyiamond pieces

In a nontrivial partition, let B_j be the number of j-sided tiles that own a positive-length boundary arc of a convex n-sided triangular-lattice canvas.
The same counting argument gives 2 B_3 + B_4 - B_6 >= 6 - n.
Indeed, each j-sided convex lattice tile has 6 - j acute angles, each boundary transition needs an acute angle of an arc-owning tile, and each of the 6 - n acute canvas corners contributes one additional acute angle.
The number of boundary transitions is at least the number of distinct arc-owning tiles.
In particular, a triangular canvas with no triangular tiles needs at least B_6 + 3 quadrilateral boundary tiles.
