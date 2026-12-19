"""Render the exact coordinate certificate as an annotated SVG (Python 3)."""
import csv
from html import escape
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = 199_394_395_200
PAL = [
    ['#EAB182','#F2CCAA','#C67851','#E2A073','#F5DEC7','#D58B60'],
    ['#91BCAC','#C8DED2','#488A78','#AED0C2','#DBEBDD','#72A593'],
    ['#9EAED0','#CBD4E9','#647DA8','#AEBFDD','#E1E7F1','#829AC4'],
]
OUT = ['#9F5839','#336756','#455D89']
lines = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1040" role="img" aria-labelledby="title desc">',
    '<title id="title">A perfect 159-piece lattice hexagon</title>',
    '<desc id="desc">The exact tiling at side 199,394,395,200. Three colors identify three groups of 53 tiles. The figure explains equal area, noncongruence, and the improved side-length bound.</desc>',
    '<rect width="1500" height="1040" fill="#FAF8F1"/>',
]
INK = '#20272B'
MUTED = '#434D51'

def txt(x,y,s,size=22,color=INK,bold=False,serif=False,anchor='start',spacing=0):
    font = 'Georgia, DejaVu Serif, serif' if serif else 'DejaVu Sans, sans-serif'
    lines.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
                 f'font-weight="{700 if bold else 400}" fill="{color}" '
                 f'text-anchor="{anchor}" letter-spacing="{spacing}">{escape(s)}</text>')

def line(x,y,xx,yy,stroke=INK,w=1,more=''):
    lines.append(f'<path d="M{x},{y} L{xx},{yy}" stroke="{stroke}" stroke-width="{w}" {more}/>')

def xy(a,b):
    return 469+382*(a+b/2)/N, 520-382*sqrt(3)*b/(2*N)

def poly(vertices,fill,stroke,w):
    points=' '.join(f'{x:.6f},{y:.6f}' for x,y in (xy(*v) for v in vertices))
    lines.append(f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>')

txt(61,54,'SOPHIE TAEUBER-ARP PROBLEM  /  EXACT CONSTRUCTION',17,'#455D54',True,spacing=2)
txt(58,124,'A perfect lattice hexagon',64,serif=True)
line(62,152,1438,152,'#BDC7BD')
with (HERE/'vertices.csv').open(newline='') as f:
    rows = list(csv.reader(f))[1:]
assert len(rows)==159
for i, row in enumerate(rows):
    vals = list(map(int,row[1:]))
    vertices = list(zip(vals[::2],vals[1::2]))
    assert int(row[0]) == i+1
    poly(vertices,PAL[i//53][(i*5+i//7)%6],'#293237',1)
poly([(N,0),(0,N),(-N,N),(-N,0),(0,-N),(N,-N)],'none',INK,3.4)
for a,b in [(N,0),(-N,N),(0,-N)]:
    line(*xy(0,0),*xy(a,b),INK,3.0)
for x in [278,660]:
    line(x,864,x,884,'#697471',1.4)
line(278,874,660,874,'#697471',1.4)
txt(469,910,'199,394,395,200 lattice edges per side',21,MUTED,True,anchor='middle')
line(891,187,891,907,'#D2DAD4')

txt(938,224,'159 tiles. Zero defect.',31,bold=True)
txt(938,264,'All tiles have exactly the same area.',21,MUTED)
txt(938,296,'No two have the same pair of side lengths.',21,MUTED)
line(938,321,1437,321,'#D2DAD4')

txt(938,368,'Three rhombi, 53 tiles each',27,bold=True)
for i,c in enumerate(OUT):
    lines.append(f'<rect x="{938+i*39}" y="387" width="30" height="20" rx="3" fill="{c}"/>')
txt(938,450,'Each panel comes from a square tiling.',21,MUTED)
txt(938,482,'The 60° lattice map turns rectangles into',21,MUTED)
txt(938,514,'lattice parallelograms.',21,MUTED)
line(938,543,1437,543,'#D2DAD4')

txt(938,590,'One quarter of the earlier side',27,bold=True)
txt(938,629,'A different layout keeps the same tile count',21,MUTED)
txt(938,661,'and cuts the side length by a factor of four.',21,MUTED)
line(938,691,1437,691,'#D2DAD4')

txt(938,738,'Why it answers Question 10.1',27,bold=True)
txt(938,777,'A perfect partition exists on the lattice.',21,MUTED)
txt(938,809,'All 12,561 pairs checked with integers.',21,MUTED)
txt(938,841,'The smallest possible hexagon is still open.',21,MUTED)

line(62,955,1438,955,'#BDC7BD')
txt(62,992,'Construction: Freeman Slaughter  ·  Seed squares: Victor Tao',18,MUTED)
txt(1438,992,'TRIANGULAR LATTICE  ·  159 PIECES',15,'#455D54',True,anchor='end',spacing=1.4)
lines.append('</svg>')
(HERE/'perfect-hexagon-annotated.svg').write_text('\n'.join(lines)+'\n')
