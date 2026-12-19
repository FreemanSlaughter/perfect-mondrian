"""Independently verify a four-vertex-per-tile CSV using integer arithmetic."""
import csv
import sys
from itertools import combinations

N = int(sys.argv[2]) if len(sys.argv)>2 else 199_394_395_200
COUNT = int(sys.argv[3]) if len(sys.argv)>3 else 159
AREA, remainder = divmod(6 * N * N, COUNT)

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def area(p):
    return abs(sum(x*v-u*y for (x,y),(u,v) in zip(p, p[1:]+p[:1])))

def length(dx,dy):
    require((dx or dy) and (dx == 0 or dy == 0 or dx+dy == 0),
            "Zero or non-lattice edge")
    return max(abs(dx),abs(dy))

def interval(p,a,b):
    values = [a*x+b*y for x,y in p]
    return min(values), max(values)

def apart(p,q):
    for a,b in ((1,0),(0,1),(1,1)):
        lo,hi = interval(p,a,b)
        qlo,qhi = interval(q,a,b)
        if hi <= qlo or qhi <= lo:
            return True
    return False

def read(filename):
    with open(filename, newline="") as f:
        rows = list(csv.reader(f))
    require(rows[0] == "id,x0,y0,x1,y1,x2,y2,x3,y3".split(","), "CSV header")
    polys=[]
    for i,row in enumerate(rows[1:],1):
        require(len(row)==9 and int(row[0])==i,"CSV row")
        v=list(map(int,row[1:]))
        polys.append(list(zip(v[::2],v[1::2])))
    return polys

def verify(polys):
    require(not remainder and len(polys)==COUNT, "Tile count")
    shapes=set()
    for p in polys:
        require(all(max(abs(x),abs(y),abs(x+y))<=N for x,y in p), "Containment")
        require(all(p[0][i]+p[2][i]==p[1][i]+p[3][i] for i in (0,1)),
                "Not a parallelogram in cyclic order")
        require(area(p)==AREA, "Wrong area or cyclic order")
        a,b,c,d = p
        shape=tuple(sorted([length(b[0]-a[0],b[1]-a[1]),length(d[0]-a[0],d[1]-a[1])]))
        require(shape not in shapes,"Congruent pair")
        shapes.add(shape)
    require(all(apart(p,q) for p,q in combinations(polys,2)),"Interior overlap")
    print(f"Verified {len(polys)} tiles, {len(polys)*(len(polys)-1)//2:,} pairs, area {AREA:,} unit triangles per tile.")

if __name__ == "__main__":
    verify(read(sys.argv[1] if len(sys.argv)>1 else "vertices.csv"))
