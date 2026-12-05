import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import math
C30, S30 = 0.92, 0.24
def P(x, y, z): return ((x - y) * C30, (x + y) * S30 + z)

WOOD='#e9cf9f'; WOODT='#f3dfb8'; WOODS='#d4b27a'
L2C='#d9b77e'; L2T='#e6c690'; L2S='#c19a5c'
PLA='#9cccf2'; PLAT='#c4e2fa'; PLAS='#6fa9db'
COL='#f2a65a'; COLT='#f8c48e'; COLS='#d9853a'
BAS='#d6d6d6'; BAST='#ececec'; BASS='#b5b5b5'
PEG='#1f4fa0'

def shade(c):
    return {'top':c[1],'fx':c[0],'fy':c[2]}

def box(ax, x0,x1,y0,y1,z0,z1, cols, lw=0.7, top=True):
    t,fx,fy = cols
    # visible: top, -x face, -y face (viewer at low x+y)
    faces = []
    faces.append(([P(x0,y0,z0),P(x0,y1,z0),P(x0,y1,z1),P(x0,y0,z1)], fx))
    faces.append(([P(x0,y0,z0),P(x1,y0,z0),P(x1,y0,z1),P(x0,y0,z1)], fy))
    if top: faces.append(([P(x0,y0,z1),P(x1,y0,z1),P(x1,y1,z1),P(x0,y1,z1)], t))
    for pts,c in faces:
        ax.add_patch(Polygon(pts, closed=True, fc=c, ec='#3a3a3a', lw=lw))

def holes(ax, z, pts, r, color='#5a4426'):
    for (x,y) in pts:
        ax.add_patch(Polygon([P(x-r,y-r,z),P(x+r,y-r,z),P(x+r,y+r,z),P(x-r,y+r,z)], closed=True, fc=color, ec='none'))

def label(ax, xy, text, txy, color='#222', bold=False):
    ax.annotate(text, xy=xy, xytext=txy, fontsize=11, color=color, fontweight='bold' if bold else 'normal',
                arrowprops=dict(arrowstyle='-', color='#888', lw=0.8), va='center')

mids = [(0,101.6,'N'),(101.6,0,'E'),(0,-101.6,'S'),(-101.6,0,'W')]
stems = [(i,j) for i in (-75,-25,25,75) for j in (-75,-25,25,75)]

def post_box(x,y):
    if x==0:
        s = 1 if y>0 else -1
        return (-12,12,min(95.6*s,109.6*s),max(95.6*s,109.6*s))
    s = 1 if x>0 else -1
    return (min(95.6*s,109.6*s),max(95.6*s,109.6*s),-12,12)

def col_box(x,y):
    return (-4,4,y-2.3,y+2.3) if x==0 else (x-2.3,x+2.3,-4,4)

def depth_sorted(items):  # far (large x+y) first
    return sorted(items, key=lambda m: -(m[0]+m[1]))

fig = plt.figure(figsize=(17,11))
ax = fig.add_axes([0.0,0.0,0.6,0.95]); ax.set_aspect('equal'); ax.axis('off')
H = 0.45  # vertical compression of tall posts for the drawing
E = 75
# base
box(ax,-114.3,114.3,-114.3,114.3,-40,-32,(BAST,BAS,BASS))
zb = -32
# posts (drawn shortened)
ptop = zb + 153*H
for (x,y,k) in depth_sorted(mids):
    a = post_box(x,y); box(ax,a[0],a[1],a[2],a[3],zb,ptop,(PLAT,PLA,PLAS))
    box(ax,x-1.1,x+1.1,y-1.1,y+1.1,ptop,ptop+4,('#4f7fd0',PEG,'#163a78'))
# L1, L2
zL1 = ptop + E; zL2 = zL1 + 6 + E*0.5
for z,cols in ((zL1,(WOODT,WOOD,WOODS)),(zL2,(L2T,L2C,L2S))):
    box(ax,-109.8,109.8,-109.8,109.8,z,z+6,cols)
    holes(ax,z+6,stems,6.3); holes(ax,z+6,[(m[0],m[1]) for m in mids],2.2,'#222')
# lower columns
zc = zL2 + 6 + E
for (x,y,k) in depth_sorted(mids):
    a = col_box(x,y); box(ax,x-1.5,x+1.5,y-1.5,y+1.5,zc-5,zc,('#4f7fd0',PEG,'#163a78')); box(ax,a[0],a[1],a[2],a[3],zc,zc+29*H*1.4,(COLT,COL,COLS))
zU1 = zc + 29*H*1.4 + E; zU2 = zU1 + 6 + E*0.5
for z,cols in ((zU1,(WOODT,WOOD,WOODS)),(zU2,(L2T,L2C,L2S))):
    box(ax,-109.8,109.8,-109.8,109.8,z,z+6,cols)
    holes(ax,z+6,stems,6.3); holes(ax,z+6,[(m[0],m[1]) for m in mids],2.2,'#222')
zc2 = zU2 + 6 + E
for (x,y,k) in depth_sorted(mids):
    a = col_box(x,y); box(ax,x-1.5,x+1.5,y-1.5,y+1.5,zc2-5,zc2,('#4f7fd0',PEG,'#163a78')); box(ax,a[0],a[1],a[2],a[3],zc2,zc2+28*H*1.4,(COLT,COL,COLS))

R = 215
def rx(z): return (R, z)
label(ax, P(114,0,-36), 'BASE (printed)', (R,-36))
label(ax, P(109.6,0,zb+60), '4 BASE POSTS (printed, new)\npeg on top, lip at the foot', (R,zb+60), '#1f4fa0', True)
label(ax, P(109.8,0,zL1+3), 'L1  bottom layer', (R,zL1+3))
label(ax, P(109.8,0,zL2+3), 'L2  top layer', (R,zL2+3))
ax.text(R+5, zL2+48, 'L1 + L2 glued = LOWER PLATE', fontsize=12, fontweight='bold', color='#7a5622')
label(ax, P(101.6,2.3,zc+15), 'lower columns (already printed)', (R,zc+15), '#b8621b')
label(ax, P(109.8,0,zU1+3), 'U1  bottom layer', (R,zU1+3))
label(ax, P(109.8,0,zU2+3), 'U2  top layer', (R,zU2+3))
ax.text(R+5, zU2+48, 'U1 + U2 glued = UPPER PLATE', fontsize=12, fontweight='bold', color='#7a5622')
label(ax, P(101.6,2.3,zc2+15), 'upper columns (lid sits on these)', (R,zc2+15), '#b8621b')
ax.set_xlim(-220, 470); ax.set_ylim(-150, zc2+90)
ax.set_title('A. Exploded view: the layers pulled apart so you can see them\n(cams, shaft, pins and lid left out; posts drawn shorter than real)', fontsize=13)

# ---------- B: cutaway of one corner hole (sliced through the hole) ----------
bx = fig.add_axes([0.6,0.12,0.4,0.75]); bx.set_aspect('equal'); bx.axis('off')
# slice at y = hole centre; show only y >= 0 half (relative), local coords: hole at (0,0)
T = 3.175
def cut_plate(z0, cols):
    t,fx,fy = cols
    # two halves either side of the hole, sliced at y=0 (front face is the cut)
    for (x0,x1) in ((-20,-1.6),(1.6,20)):
        box(bx, x0,x1,0,20,z0,z0+T,(t,fx,fy))
    # back wall of the hole (y from 1.6.. visible through cut): draw hole floor gap region as dark back
    bx.add_patch(Polygon([P(-1.6,1.6,z0),P(1.6,1.6,z0),P(1.6,1.6,z0+T),P(-1.6,1.6,z0+T)], closed=True, fc='#6b5130', ec='#3a3a3a', lw=0.5))
    box(bx,-1.6,1.6,1.6,20,z0,z0+T,(t,fx,fy))
box(bx,-12,12,0,14,-14,0,(PLAT,PLA,PLAS))
box(bx,-1.1,1.1,0,1.1,0,2.5,('#4f7fd0',PEG,'#163a78'))
box(bx,-1.5,1.5,0,1.5,2*T-3,2*T,('#f0b070','#e08a3a','#c46e22'))
cut_plate(0,(WOODT,WOOD,WOODS)); cut_plate(T,(L2T,L2C,L2S))
box(bx,-1.1,1.1,0,1.1,0,2.5,('#4f7fd0',PEG,'#163a78'))
box(bx,-1.5,1.5,0,1.5,2*T-3,2*T,('#f0b070','#e08a3a','#c46e22'))
box(bx,-4,4,0,4.6,2*T,2*T+12,(COLT,COL,COLS))
label(bx, P(-20,0,T/2), 'L1  bottom layer', (-44,-4), '#7a5622', True)
label(bx, P(-20,0,T*1.5), 'L2  top layer', (-44,9), '#7a5622', True)
label(bx, P(1.1,0,1.5), 'post peg pushes UP\ninto the hole', (16,-8), '#1f4fa0', True)
label(bx, P(1.5,0,2*T-1.5), 'column peg comes DOWN\ninto the same hole', (16,14), '#b8621b', True)
label(bx, P(12,0,-12), 'base post', (16,-20), '#1f4fa0')
label(bx, P(4,0,2*T+10), 'lower column', (16,24), '#b8621b')
bx.text(-44,-34,'Sliced through the corner hole.\nThe hole goes straight through both glued layers.\nThe two pegs meet inside with a small gap.', fontsize=11)
bx.set_xlim(-46,48); bx.set_ylim(-40,32)
bx.set_title('B. Close-up: one corner hole, cut in half', fontsize=13)
fig.savefig('guide_stack_axon.png', dpi=120)
print('ok')
