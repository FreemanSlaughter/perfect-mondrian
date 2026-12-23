"""Usage: python verify.py coordinates57.csv coordinates132.csv"""
import csv
import sys
from itertools import combinations
from math import gcd, prod
from pathlib import Path

for path in map(Path, sys.argv[1:]):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    boxes = [tuple(int(r[k]) for k in ("x0","y0","z0","x1","y1","z1")) for r in rows]
    n = len(boxes)
    D = max(map(max, boxes))
    assert [int(r["id"]) for r in rows] == list(range(1, n+1))
    assert gcd(D, *(x for b in boxes for x in b)) == 1
    shape = []
    for b in boxes:
        assert all(0 <= b[j] < b[j+3] <= D for j in range(3))
        s = tuple(sorted(b[j+3]-b[j] for j in range(3)))
        assert n*prod(s) == D**3
        shape.append(s)
    assert len(set(shape)) == n
    for a,b in combinations(boxes,2):
        assert any(a[j+3] <= b[j] or b[j+3] <= a[j] for j in range(3))
    axes = [sorted({b[j+q] for b in boxes for q in (0,3)}) for j in range(3)]
    assert all(v[0] == 0 and v[-1] == D for v in axes)
    for j,s in enumerate(axes):
        for p in s[1:-1]:
            assert any(b[j] < p < b[j+3] for b in boxes)
    L = [len(s)-1 for s in axes]
    cells = bytearray(prod(L))
    for b in boxes:
        l = [s.index(b[j]) for j,s in enumerate(axes)]
        h = [s.index(b[j+3]) for j,s in enumerate(axes)]
        for x in range(l[0],h[0]):
            for y in range(l[1],h[1]):
                for z in range(l[2],h[2]):
                    i = (x*L[1]+y)*L[2]+z
                    assert cells[i] == 0
                    cells[i] = 1
    assert all(cells)
    full = sum(D in s for s in shape)
    assert full == {57: 8, 132: 0}[n]
    print(f"{n} pieces at side {D:,}; {len(cells):,} occupied cells; {full} spanning pieces")
