# Minimum piece count

The exclusion through 23 pieces uses the planar graph reduction and exact finite-field/lifting enumeration of the upstream project, not a new independent classification. The previous research checkpoint records a full local replay through 23.

The reduction applies to rectangles: anisotropic normalization to the unit square preserves equal areas, rational coordinates and distinct widths. The upstream search excludes the larger class permitting width-height coincidences but requiring distinct widths. A smaller perfect rectangle would therefore contradict the exclusion.

| Tiles | Graphs | Boundary choices | Unresolved |
| --- | ---: | ---: | ---: |
| 5–19 | 45,976 | 901,566 | 0 |
| 20 | 72,405 | 1,520,505 | 0 |
| 21 | 377,049 | 8,295,078 | 0 |
| 22 | 822,788 | 18,924,124 | 0 |
| 23 | 4,280,533 | 102,732,792 | 0 |
| Total | 5,598,751 | 132,374,065 | 0 |

Counts 2 through 4 are excluded by the graph reduction. The minimum-piece statement is computer-assisted, and is not part of the Lean witness theorem.

Pinned upstream sources and reproduction instructions:
- [Graph reduction](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/layouts/Layouts.md)
- [Denominator bounds](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/Reductions.md)
- [Search through 22](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/README.md)
- [Search through 23](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/twentythree.md)
- [Reported uniqueness at 24](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/search/Minimum.md)

The previous replay used the upstream layout solver through 19, layout21 for 20 and 21, layout22 for 22, and layout24 in 23-piece mode for 23. It regenerated the 24-piece graph inputs but did not replay the full 24-piece arithmetic classification. The full prior checkpoint archive contains the replay and audit drivers and complete retained batch data.
