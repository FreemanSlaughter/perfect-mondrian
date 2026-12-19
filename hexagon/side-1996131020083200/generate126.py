import csv, json, sys
from fractions import Fraction as F
from pathlib import Path

def read(p):
    with open(p, newline="") as f:
        return [tuple(map(int, row[1:])) for row in list(csv.reader(f))[1:]]

n = 1996131020083200
s1, s2, s3 = 213102489600, 20055974400, 26335108800
a = next(b["tiles"] for b in json.loads(Path("irreducible.json").read_text())
         if b["side"] == s1)
b, c = read("inset25.csv"), read("inset27.csv")
X, W, H = 8977878000, 17357230800, 25686460800
assert sum(x >= X and x+w <= X+W and y+h <= H for x,y,w,h in c) == 27
c = [(X+F(y*W,H), F((x-X)*H,W), F(h*W,H), F(w*H,W))
     if x >= X and x+w <= X+W and y+h <= H else (x,y,w,h)
     for x,y,w,h in c]
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["id","x0","y0","x1","y1","x2","y2","x3","y3"])
d = [(1,0), (-1,1), (0,-1)]
j = 0
for i, (s, panel) in enumerate(zip((s1,s2,s3),(a,b,c))):
    assert len(panel) == 42
    (ux,uy), (vx,vy) = d[i], d[(i+1)%3]
    for x,y,w,h in panel:
        xy = []
        for p,q in ((x,y),(x+w,y),(x+w,y+h),(x,y+h)):
            xy.extend((F(n,s)*(ux*p+vx*q), F(n,s)*(uy*p+vy*q)))
        assert all(z.denominator == 1 for z in xy)
        j += 1
        out.writerow([j, *map(int,xy)])
