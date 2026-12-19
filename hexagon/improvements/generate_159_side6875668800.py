"""An exact perfect triangular-lattice hexagon.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu.

The 24- and 26-piece seed squares come from platers/mondrian-problem, pinned at
https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect
This generator certifies existence, not global minimality.
Run with Python 3 (standard library only); the CSV is written to stdout.
"""
import csv, sys
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Run this generator without Python optimization (-O).")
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

def unit(seed):
    d, tiles = seed
    return [tuple(Q(v,d) for v in tile) for tile in tiles]

def T(P):
    return [(y,x,h,w) for x,y,w,h in P]

def J(P,R):
    a=Q(len(P),len(P)+len(R))
    return [(a*x,y,a*w,h) for x,y,w,h in P] + [
        (a+(1-a)*x,y,(1-a)*w,h) for x,y,w,h in R
    ]

A,B=unit(A),unit(B)

I=[(Q(0),Q(0),Q(1),Q(1))]
def build(recipe):
    if isinstance(recipe,str):return {'A':A,'B':B,'I':I}[recipe]
    if recipe[0]=='T':return T(build(recipe[1]))
    return J(build(recipe[1]),build(recipe[2]))
N = 6875668800
RECIPES = [['J', ['T', ['J', 'I', 'A']], ['T', ['J', 'I', ['T', ['J', 'I', ['T', 'B']]]]]], ['J', 'I', ['T', ['J', ['T', 'A'], ['T', ['J', 'I', ['T', ['J', 'I', ['T', 'B']]]]]]]], ['J', ['T', 'B'], ['T', ['J', 'I', ['T', 'B']]]]]
panels=[build(r) for r in RECIPES]
basis=[(1,0),(-1,1),(0,-1)]
out=csv.writer(sys.stdout,lineterminator="\n")
out.writerow("id,x0,y0,x1,y1,x2,y2,x3,y3".split(","))
idx=0
for i,R in enumerate(panels):
    (a,b),(c,d)=basis[i],basis[(i+1)%3]
    for tile in R:
        positions=[N*f for f in tile]
        assert all(f.denominator==1 for f in positions)
        x,y,w,h=map(int,positions)
        idx+=1
        out.writerow([idx]+[z for u,v in ((x,y),(x+w,y),(x+w,y+h),(x,y+h))
                            for z in (a*u+c*v,b*u+d*v)])
