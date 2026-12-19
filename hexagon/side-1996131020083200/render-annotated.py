import csv
from math import sqrt
from pathlib import Path
from xml.sax.saxutils import escape

N = 1996131020083200
C = Path(__file__).resolve().parent
with (C / 'hexagon-126.csv').open(newline='') as f:
    rows = [[int(x) for x in row] for row in list(csv.reader(f))[1:]]
assert len(rows) == 126
out = []
def add(s):
    out.append(s)
def label(x,y,value,size,color='#172723',weight=400,align='start',tracking=0,fam='DejaVu Sans'):
    add(f'<text x="{x}" y="{y}" text-anchor="{align}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{color}" letter-spacing="{tracking}">{escape(value)}</text>')
def project(x,y):
    return 500+340*(x+y/2)/N, 467-340*sqrt(3)*y/(2*N)
def points(xy):
    return ' '.join(f'{x:.9f},{y:.9f}' for x,y in map(lambda v: project(*v),xy))
def rect(x,y,w,h,fill,rad=0):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill}"/>')

add('<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1180" viewBox="0 0 1000 1180" role="img" aria-labelledby="title desc">')
add('<title id="title">126 pieces: a new perfect lattice hexagon</title>')
add('<desc id="desc">Exact diagram of 126 equal-area and pairwise noncongruent parallelograms. Three panels have 42 tiles each. The previous 153-piece example used 27 more tiles. The minimum is unknown, and the smallest-side bound is unchanged.</desc>')
rect(0,0,1000,1180,'#f7f4ed')
rect(57,45,44,5,'#b8713b',2.5)
label(115,53,'SOPHIE TAEUBER-ARP PROBLEM',19,'#385454',700,tracking=2.6)
label(56,118,'A perfect hexagon in 126 pieces',49,weight=700)
label(59,155,'Exact triangular-lattice coordinates · Three panels of 42 distinct tiles',22,'#44605a')
palettes=[
 ['#eaaa56','#f4cb8c','#f5e0bb','#ce8746','#f9edd8'],
 ['#70a7a4','#a8ceca','#d6e6dd','#4c8b8e','#e4f0e9'],
 ['#db846a','#efb5a1','#f0cdbf','#ba654f','#f7e2d9']
]
add('<g stroke="#253831" stroke-width="0.59" stroke-linejoin="round">')
for i,*v in rows:
    index=(i-1)//42
    variant=((i*53)^(i>>2))%5
    add(f'<polygon points="{points(list(zip(v[::2],v[1::2])))}" fill="{palettes[index][variant]}"/>')
add('</g>')
add('<g fill="none" stroke="#253831" stroke-width="2.6" stroke-linejoin="round">')
add('<polygon points="'+points([(N,0),(0,N),(-N,N),(-N,0),(0,-N),(N,-N)])+'"/>')
for p in [(N,0),(-N,N),(0,-N)]:
    x,y=project(*p)
    add(f'<path d="M500 467 L{x:.7f} {y:.7f}"/>')
add('</g>')
label(500,793,'Each tile covers exactly 1/126 of the canvas.',24,'#304640',700,'middle')
rect(55,829,890,116,'#eae6db',15)
label(83,863,'FEWEST PIECES IN THIS REPOSITORY',15,'#405750',700,tracking=1.7)
label(83,920,'153 → 126',46,weight=700)
rect(606,861,308,56,'#234a45',28)
label(760,898,'27 FEWER TILES',22,'#ffffff',700,'middle',1.5)
label(56,987,'SIDE LENGTH',15,'#405750',700,tracking=1.7)
label(56,1024,'1,996,131,020,083,200',28,weight=700)
label(56,1056,'Does not improve the smallest-side bound.',20,'#344a43')
label(540,987,'EXACT VERIFICATION',15,'#405750',700,tracking=1.7)
label(540,1024,'7,875 tile pairs checked',26,weight=700)
label(540,1056,'Equal areas; no repeated shapes.',20,'#344a43')
add('<path d="M56 1090 H944" stroke="#cec5b5"/>')
label(56,1123,'Square sources: Mia Müßig and Victor Tao’s catalogue.',17,'#344a43')
label(56,1150,'This is an upper bound on the minimum piece count, not a proof of minimality.',16,'#344a43')
add('</svg>')
(C / 'hexagon-126-annotated.svg').write_text('\n'.join(out)+'\n',encoding='utf-8')
