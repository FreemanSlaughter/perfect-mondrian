"""Exact triangular-lattice hexagon from Victor Tao's 24- and 26-piece seeds."""
import csv, sys
from itertools import combinations
N, K = 797577580800, 53
def div(a,b):
    q,r=divmod(a,b)
    assert not r
    return q
def seed(d,g,ws):
    z=[0]*div(d,g); R=[]
    A=div(d*d,len(ws))
    for k in ws:
        y=min(z); x=z.index(y); w=k*g; h=div(A,w)
        assert z[x:x+k]==[y]*k
        R.append((x*g,y,w,h)); z[x:x+k]=[y+h]*k
    assert z==[d]*len(z)
    return d,R
A=seed(4435200,275,[768,1280,14080,1408,12672,1584,11088,1848,7700,1540,5775,1925,4200,1575,1920,6720,1680,3465,2688,1792,2240,5040,5376,8960])
B=seed(2402400,350,[5775,825,264,3465,2310,315,3150,660,1650,350,2800,400,2400,2475,576,768,1056,1980,495,2640,2816,880,2304,1280,2880,6600])
def t(Q):
    d,R=Q
    return d,[(y,x,h,w) for x,y,w,h in R]
def e(Q):
    d,R=t(Q); k=len(R)
    return (k+1)*d,[(k*x,(k+1)*y,k*w,(k+1)*h) for x,y,w,h in R]+[(k*d,0,d,(k+1)*d)]
C=e(B); D=e(e(C))
U=[(1,0),(-1,1),(0,-1)]
P=[]; L=set()
for i,group in enumerate(((t(B),t(C)),(A,t(D)),(t(A),D))):
    u,v=U[i],U[(i+1)%3]; off=0
    for d,R in group:
        W=div(N*len(R),K)
        for x,y,w,h in R:
            x,y,w,h=off+div(W*x,d),div(N*y,d),div(W*w,d),div(N*h,d)
            assert w>0 and h>0 and K*w*h==N*N
            L.update((w,h))
            P.append([(a*u[0]+b*v[0],a*u[1]+b*v[1])
                      for a,b in ((x,y),(x+w,y),(x+w,y+h),(x,y+h))])
        off+=W
    assert off==N
I=[[(min(v),max(v)) for v in zip(*[(x,y,x+y) for x,y in p])] for p in P]
assert len(P)==159 and len(L)==318
assert all(-N<=a<=b<=N for p in I for a,b in p)
assert all(any(b<=c or d<=a for (a,b),(c,d) in zip(p,q))
           for p,q in combinations(I,2))
# Closed tiles with disjoint interiors contained in the hexagon cover it by total area.
out=csv.writer(sys.stdout)
out.writerow("id,x0,y0,x1,y1,x2,y2,x3,y3".split(","))
for i,p in enumerate(P,1):
    out.writerow([i]+[v for xy in p for v in xy])
