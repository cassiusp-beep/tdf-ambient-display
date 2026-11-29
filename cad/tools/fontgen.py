"""Text to outline polylines (closed loops) with fontTools. Cap height normalised to 10 units. Usage: fontgen.py out.json 'str1' 'str2' ..."""
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
FONT = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
f = TTFont(FONT); gs = f.getGlyphSet(); cmap = f.getBestCmap(); hmtx = f['hmtx']
cap = f['OS/2'].sCapHeight or 1467
class Pen(BasePen):
    def __init__(s, gs, dx):
        super().__init__(gs); s.loops = []; s.cur = None; s.dx = dx
    def _moveTo(s, p): s.cur = [self_pt(p, s.dx)]
    def _lineTo(s, p): s.cur.append(self_pt(p, s.dx))
    def _curveToOne(s, a, b, c):
        p0 = s._getCurrentPoint()
        for i in range(1, 9):
            t = i / 8; u = 1 - t
            s.cur.append(self_pt((u**3*p0[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t**3*c[0], u**3*p0[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t**3*c[1]), s.dx))
    def _qCurveToOne(s, a, b):
        p0 = s._getCurrentPoint()
        for i in range(1, 7):
            t = i / 6; u = 1 - t
            s.cur.append(self_pt((u*u*p0[0]+2*u*t*a[0]+t*t*b[0], u*u*p0[1]+2*u*t*a[1]+t*t*b[1]), s.dx))
    def _closePath(s):
        if s.cur and s.cur[0] != s.cur[-1]: s.cur.append(s.cur[0])
        s.loops.append(s.cur); s.cur = None
    _endPath = _closePath
def self_pt(p, dx): return (round((p[0] + dx) * 10 / cap, 4), round(p[1] * 10 / cap, 4))
out = {}
for s in sys.argv[2:]:
    x = 0; loops = []
    for ch in s:
        gn = cmap[ord(ch)]
        pen = Pen(gs, x); gs[gn].draw(pen); loops += pen.loops
        x += hmtx[gn][0]
    out[s] = loops
json.dump(out, open(sys.argv[1], 'w'))
print({k: len(v) for k, v in out.items()})
