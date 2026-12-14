"""Textures for the Wave Box exterior renders (Rhino). Writes cad/rhino/tex/*.png.

Colours are sampled from the showcase photos (IMG_4873 at 1.2 s, IMG_4852 at 26 s), Dec 13 2026:
  pin top mint #CCE8B7; pin side gradient, top down, repeating about every 15 mm:
  mint, teal #7A9BA6, periwinkle #6A81B3, violet #726F9E, mauve #A989A1, rose #C59494, peach #C2A68E, mint.
  birch ply face #E3DCBF (lid, lit), shell face #D9D4C0; laser-cut edge #2C2610 to #393021.
Engraving text and placement copy laser_gen.py (N face: 'Wave Box' 9 mm at 40 mm up, credit 3.6 mm at 30 mm up).
Usage: python3 render_textures.py
"""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'rhino', 'tex'); os.makedirs(OUT, exist_ok=True)
PX = 8.0                      # pixels per mm
VER = '_v13'                  # bump when a texture changes, so Rhino cannot reuse a cached image
SHELL_W, SHELL_H, LID_W = 235.95, 227.6, 249.95
rng = np.random.default_rng(7)

# pin side gradient: (mm down from the cap top, colour). Used by the Rhino script to colour 0.5 mm layers.
PERIOD = 17.5   # Dec 13, from the HDR original IMG_4873 (tone-mapped by AVFoundation) at 1.35 s, about 3.2 px/mm:
# top green, thin teal, royal blue about 4 mm, violet blend, coral about 5 mm, olive blend, green about 3 mm, then blue again.
STOPS = [(0.0, '#8CC46A'), (1.4, '#8CC46A'), (2.2, '#4C76A0'), (3.0, '#3F5FA8'), (6.0, '#3F5FA8'), (7.0, '#7A5C8C'),
         (8.0, '#C8665C'), (12.5, '#C8665C'), (13.6, '#B07A52'), (14.6, '#8FA060'), (15.6, '#7DB86A'), (17.5, '#8CC46A')]

def hexrgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)

SAT, VAL = 1.0, 1.0   # colours above are already estimated surface colours           # photo samples are exposure-washed; restore pigment saturation (judged against the photos)
def pigment(rgb):
    import colorsys
    h, l, sat = colorsys.rgb_to_hls(*(c / 255.0 for c in rgb))
    r, g, b = colorsys.hls_to_rgb(h, l * VAL, min(1.0, sat * SAT))
    return [int(round(x * 255)) for x in (r, g, b)]

def pin_colour(d):
    return pigment(_pin_colour(d))

def _pin_colour(d):
    d = d % PERIOD
    for (a, ca), (b, cb) in zip(STOPS, STOPS[1:]):
        if a <= d <= b:
            t = 0 if b == a else (d - a) / (b - a)
            return (hexrgb(ca) * (1 - t) + hexrgb(cb) * t).round().astype(int).tolist()
    return hexrgb(STOPS[-1][1]).astype(int).tolist()

def noise(h, w, cell):
    g = rng.random((max(2, int(h / cell)) + 2, max(2, int(w / cell)) + 2))
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), float) / 255

def birch(w_mm, h_mm, base, seed_shift=0, vertical=True):
    """Rotary-cut birch face: low-contrast wavy grain plus a few darker streaks."""
    w, h = int(w_mm * PX), int(h_mm * PX)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    along, across = (yy, xx) if vertical else (xx, yy)
    warp = 60 * noise(h, w, 260) + 18 * noise(h, w, 70)
    rings = np.sin((across + warp + seed_shift) / (14 + 6 * noise(h, w, 400)) * 2 * np.pi)
    figure = (np.clip(rings, 0, 1) ** 6) * (0.4 + 0.6 * noise(h, w, 90))   # faint, broken latewood lines
    blotch = noise(h, w, 180) - 0.5
    fibre = noise(h, w, 3) - 0.5
    col = hexrgb(base)[None, None, :] * np.ones((h, w, 1))
    dark = np.array([0.82, 0.76, 0.66])
    col = col * (1 - 0.07 * figure[..., None] * (1 - dark) * 3)
    col = col * (1 + 0.035 * blotch[..., None]) * (1 + 0.02 * fibre[..., None])
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8))

SCAN = os.path.join(OUT, 'dl', 'white_maple_veneer_diff_2k.jpg')   # Poly Haven CC0 white maple veneer scan
_scan = None
def maple(w_mm, h_mm, base, seed_shift=0, vertical=True, contrast=1.0):
    """Real veneer scan, colour-matched to the photo base colour. Returns (colour image, grain bump image)."""
    global _scan
    if _scan is None: _scan = np.asarray(Image.open(SCAN).convert('RGB'), float)
    sc = _scan if not vertical else np.rot90(_scan)
    w, h = int(w_mm * PX), int(h_mm * PX)
    sc = np.roll(sc, seed_shift * 37, axis=1)
    if sc.shape[0] < h or sc.shape[1] < w:
        sc = np.asarray(Image.fromarray(sc.astype(np.uint8)).resize((max(w, sc.shape[1]), max(h, sc.shape[0])), Image.BICUBIC), float)
    sc = sc[:h, :w]
    mean = sc.reshape(-1, 3).mean(0)
    rel = sc / mean[None, None, :]
    rel = 1 + (rel - 1) * contrast
    col = hexrgb(base)[None, None, :] * rel * (1 + 0.035 * np.sin(seed_shift * 1.7))   # each panel a slightly different sheet
    lum = sc.mean(2)
    hp = lum - np.asarray(Image.fromarray(lum.astype(np.uint8)).filter(ImageFilter.GaussianBlur(12)), float)
    bump = np.clip(128 + hp * 0.15, 0, 255).astype(np.uint8)
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)), Image.fromarray(bump)

def engrave_bump(bm, text, cx_mm, y_up_mm, cap_mm):
    d = Image.new('L', bm.size, 0); dr = ImageDraw.Draw(d)
    f = font(int(cap_mm * PX / 0.716)); w = dr.textlength(text, font=f)
    dr.text((cx_mm * PX - w / 2, bm.size[1] - y_up_mm * PX), text, font=f, fill=255, anchor='ls')
    m = np.asarray(d.filter(ImageFilter.GaussianBlur(0.8)), float) / 255
    return Image.fromarray(np.clip(np.asarray(bm, float) * (1 - m) + 60 * m, 0, 255).astype(np.uint8))

def font(px, bold=True):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf' if bold else '/System/Library/Fonts/Supplemental/Arial.ttf', px)

def engrave(im, text, cx_mm, y_up_mm, cap_mm):
    """Laser raster engraving: a scorched brown fill with soft edges. y_up_mm = baseline height above the panel bottom."""
    d = Image.new('L', im.size, 0); dr = ImageDraw.Draw(d)
    f = font(int(cap_mm * PX / 0.716))                         # Arial cap height is 0.716 em
    w = dr.textlength(text, font=f)
    dr.text((cx_mm * PX - w / 2, im.size[1] - y_up_mm * PX), text, font=f, fill=255, anchor='ls')
    m = np.asarray(d.filter(ImageFilter.GaussianBlur(0.8)), float)[..., None] / 255
    burn = hexrgb('#8B6B48') * (0.92 + 0.08 * noise(im.size[1], im.size[0], 4)[..., None])
    a = np.asarray(im, float)
    return Image.fromarray(np.clip(a * (1 - m) + burn * m, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    shell_base, lid_base = '#DCCBA6', '#DCCBA2'   # photo: shell #BAAD90 in shade, lid #D1BC8A
    def save(nm, im, bm):
        im.save(os.path.join(OUT, '%s%s.png' % (nm, VER))); bm.save(os.path.join(OUT, '%s_bump%s.png' % (nm, VER)))
    for nm, shift in (('W', 0), ('E', 31)):
        save('shell_' + nm, *maple(SHELL_W, SHELL_H, shell_base, shift))
    sface, sb = maple(SHELL_W, SHELL_H, shell_base, 57)
    for t, y, c in (('iNaturalist observations per minute', 40, 5.0), ('slow < 100    okay 100 to 120    FAST > 120', 30, 4.0)):
        sface = engrave(sface, t, SHELL_W / 2, y, c * 0.716); sb = engrave_bump(sb, t, SHELL_W / 2, y, c * 0.716)
    save('shell_S', sface, sb)
    n, nb = maple(SHELL_W, SHELL_H, shell_base, 113)
    for t, y, c in (('Wave Box', 40, 9.0), ('Cassius Palacio, TDF PhysComp, Dec 2026', 30, 3.6)):
        n = engrave(n, t, SHELL_W / 2, y, c * 0.716); nb = engrave_bump(nb, t, SHELL_W / 2, y, c * 0.716)
    save('shell_N', n, nb)
    save('lid_top', *maple(LID_W, LID_W, lid_base, 5, vertical=False, contrast=1.1))
    # printed pin top: diagonal top-layer lines (18 per 8 mm tile, about 0.44 mm pitch, tiles seamlessly) + slight mottling
    N = 800; yy, xx = np.mgrid[0:N, 0:N].astype(float)
    warp = 3.0 * (noise(N, N, 120) - 0.5)                        # slightly wandering lines, not a perfect raster
    lines = np.cos((xx + yy + warp * 8) / N * 18 * 2 * np.pi) * (0.6 + 0.4 * noise(N, N, 90))
    mott = noise(N, N, 60) - 0.5
    for k, tint in enumerate((1.0, 0.96, 1.035, 0.985)):          # four filament-lot tints, spread over the 16 posts
        g = np.array([0x92, 0xC5, 0x6E], float)[None, None, :] * tint * (1 + 0.022 * lines[..., None] + 0.05 * mott[..., None])
        Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).save(os.path.join(OUT, 'pin_top_col%d%s.png' % (k, VER)))
    Image.fromarray(np.clip(128 + 5 * lines, 0, 255).astype(np.uint8)).save(os.path.join(OUT, 'pin_top_lines_b%s.png' % VER))   # bump: lines only, faint (HDRI reflections exaggerate any mottle)
    # laser char on cut edges: uneven toasted brown with darker streaks
    M = 512; streak = noise(M, M, 4) * 0.5 + noise(M, M, 30) * 0.5
    c = np.array([112, 80, 50], float)[None, None, :] * (0.78 + 0.4 * streak[..., None])
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(os.path.join(OUT, 'edge_char%s.png' % VER))
    # FDM layer lines for the pin sides: 10 ridges of 0.2 mm over one texture tile (mapped to 2.0 mm of height)
    yy = np.arange(400)[:, None] * np.ones((1, 64))
    ridge = 0.5 + 0.5 * np.cos(yy / 40.0 * 2 * np.pi)
    ridge = 128 + 70 * (ridge ** 0.6 - 0.5) + 6 * (noise(400, 64, 2) - 0.5)
    Image.fromarray(np.clip(ridge, 0, 255).astype(np.uint8)).save(os.path.join(OUT, 'pla_layer_lines%s.png' % VER))
    # pin top: textured PEI sparkle, as a bump map
    s = 0.5 + 0.03 * (noise(1024, 1024, 1.0) - 0.5) + 0.015 * (noise(1024, 1024, 3) - 0.5)
    Image.fromarray((np.clip(s, 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, 'pin_top_bump%s.png' % VER))
    # the layer colours, for the Rhino script
    layers = [pin_colour(i * 0.5 + 0.25) for i in range(70)]
    layers[0] = [0x92, 0xC5, 0x6E]   # top face: leaf green, photo median #95BE71 on lit tops
    json.dump({'layer_mm': 0.5, 'colours': layers, 'period_mm': PERIOD, 'stops': STOPS}, open(os.path.join(OUT, 'pin_layers.json'), 'w'))
    strip = Image.new('RGB', (70 * 8, 60))
    for i, c in enumerate(layers): ImageDraw.Draw(strip).rectangle((i * 8, 0, i * 8 + 7, 59), fill=tuple(c))
    strip.save(os.path.join(OUT, 'pin_layers_preview.png'))
    print('wrote', sorted(os.listdir(OUT)))
