"""Render exact certificates. Requires matplotlib only for the figures.
Freeman Slaughter, University of South Florida, fslaughter@usf.edu.
"""
from pathlib import Path
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT=Path(__file__).resolve().parent
DATA={p['name']:p for p in json.loads((ROOT/'partitions.json').read_text())['partitions']}
PALETTE=['#A9CDDD','#EEC09B','#CFDCB8','#E6AAC0','#D9CCE8','#F0DB95']

def physical(p,metric,scale=1):
    return [((x+y/2)/scale,math.sqrt(3)*y/(2*scale)) if metric=='triangular_lattice'
            else (x/scale,y/scale) for x,y in p]

def centroid(p):
    pairs=list(zip(p,p[1:]+p[:1]))
    s=sum(x*v-y*u for (x,y),(u,v) in pairs)
    return (sum((x+u)*(x*v-y*u) for (x,y),(u,v) in pairs)/(3*s),
            sum((y+v)*(x*v-y*u) for (x,y),(u,v) in pairs)/(3*s))

def draw(ax,record,colors=None,labels=True,grid=False,scale=1):
    metric=record['metric'];canvas=physical(record['canvas'],metric,scale)
    if colors is None:colors=list(range(len(record['tiles'])))
    for i,tile in enumerate(record['tiles']):
        p=physical(tile,metric,scale)
        ax.add_patch(Polygon(p,facecolor=PALETTE[colors[i]%len(PALETTE)],edgecolor='#263C49',linewidth=1.1,zorder=2))
        if labels:
            x,y=centroid(p);ax.text(x,y,str(i+1),ha='center',va='center',fontsize=19,color='#192E3B',zorder=4)
    outline=Polygon(canvas,fill=False,edgecolor='#263C49',linewidth=1.8,zorder=5);ax.add_patch(outline)
    if grid and metric=='triangular_lattice':
        xs=[p[0] for p in record['canvas']];ys=[p[1] for p in record['canvas']]
        lx,ux=min(xs)-1,max(xs)+1;ly,uy=min(ys)-1,max(ys)+1
        segments=[]
        for x in range(lx,ux+1):segments.append([(x,ly),(x,uy)])
        for y in range(ly,uy+1):segments.append([(lx,y),(ux,y)])
        for s in range(lx+ly,ux+uy+1):segments.append([(lx,s-lx),(ux,s-ux)])
        for line in segments:
            ps=physical(line,metric,scale)
            artist,=ax.plot([x for x,y in ps],[y for x,y in ps],color='#344B59',alpha=.16,lw=.45,zorder=3)
            artist.set_clip_path(outline)
    xx=[x for x,y in canvas];yy=[y for x,y in canvas]
    pad=max(max(xx)-min(xx),max(yy)-min(yy))*.075
    ax.set_xlim(min(xx)-pad,max(xx)+pad);ax.set_ylim(min(yy)-pad,max(yy)+pad)
    ax.set_aspect('equal');ax.axis('off')

def shared_edge(p,q):
    for a,b in zip(p,p[1:]+p[:1]):
        for c,d in zip(q,q[1:]+q[:1]):
            cross=lambda t:(b[0]-a[0])*(t[1]-a[1])-(b[1]-a[1])*(t[0]-a[0])
            if cross(c)==cross(d)==0:
                axis=0 if a[0]!=b[0] else 1
                if max(min(a[axis],b[axis]),min(c[axis],d[axis]))<min(max(a[axis],b[axis]),max(c[axis],d[axis])):return True
    return False

def coloring(tiles):
    g=[set() for _ in tiles]
    for i in range(len(tiles)):
        for j in range(i):
            if shared_edge(tiles[i],tiles[j]):g[i].add(j);g[j].add(i)
    c={}
    while len(c)<len(tiles):
        v=max((i for i in range(len(tiles)) if i not in c),key=lambda i:(len({c[j] for j in g[i] if j in c}),len(g[i])))
        used={c[j] for j in g[v] if j in c};c[v]=next(i for i in range(len(PALETTE)) if i not in used)
    return [c[i] for i in range(len(tiles))]

fig=plt.figure(figsize=(12,5.6),facecolor='white')
fig.text(.04,.96,'Three exact perfect partitions',fontsize=25,fontweight='bold',color='#192E3B',va='top')
fig.text(.04,.884,'Two equal-area pieces, integer side lengths, no congruent pair',fontsize=14,color='#536471',va='top')
items=[('right_triangle_2','Right triangle','Each area = 12'),
       ('lattice_trapezoid_2','Isosceles trapezoid',r'Each area = $6\sqrt{3}$'),
       ('lattice_pentagon_2_quadrilaterals','Convex pentagon',r'Each area = $12\sqrt{3}$')]
for i,(key,title,area) in enumerate(items):
    ax=fig.add_axes([.035+i*.325,.19,.30,.58]);draw(ax,DATA[key],grid=True)
    ax.set_title(title,fontsize=16,color='#192E3B',pad=8)
    fig.text(.185+i*.325,.135,area,ha='center',fontsize=14,color='#263C49')
fig.text(.04,.055,'The triangle is not equilateral. The pentagon is not regular.',fontsize=12,color='#536471')
fig.text(.04,.018,'Middle and right: convex polyiamonds on the triangular lattice. Exact coordinates are in the certificate.',fontsize=11,color='#536471')
fig.savefig(ROOT/'perfect_polygon_examples.png',dpi=180,facecolor='white')
plt.close(fig)

rec=DATA['pentagon49'];d=rec['seed_side']
fig=plt.figure(figsize=(15,4.1),facecolor='white')
fig.text(.04,.96,'A perfect 49-piece pentagonal canvas',fontsize=25,fontweight='bold',color='#192E3B',va='top')
fig.text(.04,.83,'48 integer-sided parallelograms and one equilateral triangle, all equal in area and pairwise noncongruent',fontsize=13,color='#536471',va='top')
ax=fig.add_axes([.035,.22,.93,.54]);draw(ax,rec,colors=coloring(rec['tiles']),labels=False,scale=d)
p=physical(rec['tiles'][-1],rec['metric'],d);x,y=centroid(p)
ax.text(x,y,'49',ha='center',va='center',fontsize=12,color='#192E3B')
fig.text(.04,.105,r'From two stretched copies of the 24-piece Mondrian square. Common area: $169d^2\sqrt{3}/4$, where $d=4,435,200$.',fontsize=12,color='#263C49')
fig.text(.04,.035,'Triangular-lattice coordinates; irregular convex pentagon. Existence is certified; no minimum-size claim is made.',fontsize=11,color='#536471')
fig.savefig(ROOT/'perfect_pentagon49.png',dpi=180,facecolor='white')
plt.close(fig)
print('Rendered perfect_polygon_examples.png and perfect_pentagon49.png')
