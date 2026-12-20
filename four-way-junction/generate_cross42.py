"""Generate an exact 42-tile perfect square with a four-way junction.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

Sources: the 24-tile core and 17-tile outer frame from
https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect
Frame certificate: perfect/inset25.csv.
This changes the filling of the 25-tile opening.
The generator uses only Python standard-library exact arithmetic.
Coordinates in the output CSV are id,x,y,width,height.
"""
import csv
import math
import sys
from fractions import Fraction as Q

SOURCE_SIDE = 20055974400
OUTER = [(0, 0, 492602880, 19442016000), (492602880, 0, 521579520, 18361904000), (1014182400, 0, 556351488, 17214285000), (18261078528, 0, 635830272, 15062499375), (18896908800, 0, 596090880, 16066666000), (19492999680, 0, 562974720, 17011764000), (0, 19442016000, 15599091200, 613958400), (9359454720, 17907120000, 6239636480, 1534896000), (492602880, 18361904000, 8866851840, 1080112000), (1014182400, 17214285000, 8345272320, 1147619000), (4908642816, 15062499375, 4450811904, 2151785625), (1570533888, 14345237500, 3338108928, 2869047500), (4908642816, 14345237500, 13352435712, 717261875), (9359454720, 15062499375, 9537454080, 1004166625), (9359454720, 16066666000, 10133544960, 945098000), (9359454720, 17011764000, 10696519680, 895356000), (15599091200, 17907120000, 4456883200, 2148854400)]
BLOCK = (1570533888, 0, 18261078528, 14345237500)
CORE_SIDE = 4435200
GRID = 275
WIDTHS = [768,1280,14080,1408,12672,1584,11088,1848,7700,1540,5775,1925,4200,1575,1920,6720,1680,3465,2688,1792,2240,5040,5376,8960]

def exact_div(a,b):
    q,r=divmod(a,b)
    if r:
        raise ValueError("Nonintegral seed dimension")
    return q

def construct():
    heights=[0]*exact_div(CORE_SIDE,GRID)
    area=exact_div(CORE_SIDE*CORE_SIDE,len(WIDTHS))
    core=[]
    for count in WIDTHS:
        y=min(heights)
        x=heights.index(y)
        w=count*GRID
        h=exact_div(area,w)
        if heights[x:x+count] != [y]*count:
            raise ValueError("Seed skyline mismatch")
        core.append(tuple(Q(v,CORE_SIDE) for v in (x*GRID,y,w,h)))
        heights[x:x+count]=[y+h]*count
    if heights != [CORE_SIDE]*len(heights):
        raise ValueError("Seed does not close")
    core=[(y,x,h,w) for x,y,w,h in core]
    core=[(1-x-w,y,w,h) for x,y,w,h in core]
    f=Q(24,25)
    filling=[(f*x,y,f*w,h) for x,y,w,h in core]+[(f,Q(0),Q(1,25),Q(1))]
    x0,y0,x1,y1=(Q(v,SOURCE_SIDE) for v in BLOCK)
    tiles=[tuple(Q(v,SOURCE_SIDE) for v in tile) for tile in OUTER]
    tiles += [(x0+(x1-x0)*x,y0+(y1-y0)*y,(x1-x0)*w,(y1-y0)*h) for x,y,w,h in filling]
    side=math.lcm(*(v.denominator for tile in tiles for v in tile))
    return side,[tuple(int(side*v) for v in tile) for tile in tiles]

def main():
    side,tiles=construct()
    out=csv.writer(sys.stdout,lineterminator="\n")
    out.writerow(["id","x","y","width","height"])
    out.writerows((i,*tile) for i,tile in enumerate(tiles,1))

if __name__ == "__main__":
    main()
