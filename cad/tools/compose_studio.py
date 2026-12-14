"""Finish and assemble the Wave Box studio set. Usage: python3 compose_studio.py v07
Reads renders/studio/raw_<v>_*.png and frames/<v>_*; writes <v>_hero/closeup/side/high_3q, <v>_elevation_wave_trail, <v>_on_four_moments."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from photo_finish import finish
V = sys.argv[1]; D = os.path.join(HERE, '..', 'renders', 'studio'); os.chdir(D)
F = '/System/Library/Fonts/Supplemental/Arial.ttf'; GREY = (85, 85, 85)
for s in ['hero', 'closeup', 'side']:
    finish(Image.open('raw_%s_%s.png' % (V, s))).save('%s_%s.png' % (V, s))
finish(Image.open('raw_%s_top.png' % V).crop((0, 0, 3000, 2350))).save('%s_high_3q.png' % V)
fr = [Image.open('frames/%s_elevation_diag_theta%03d.png' % (V, t)).convert('RGBA') for t in (0, 30, 60, 90)]
W, H = fr[0].size; a = np.array(fr[-1])[..., 3]; top = int(np.where(a.max(1) > 20)[0].min())
band = (top - 120, top + 430); bh = band[1] - band[0]
out = Image.new('RGBA', (W, bh + 240), (255, 255, 255, 255))
for f, al in zip(fr, [0.18, 0.32, 0.55, 1.0]):
    c = np.array(f.crop((0, band[0], W, band[1]))).astype(float); c[..., 3] = np.where(c[..., 3] < 40, 0, c[..., 3]) * al
    L = Image.new('RGBA', out.size, (0, 0, 0, 0)); L.paste(Image.fromarray(c.astype(np.uint8)), (0, 0)); out.alpha_composite(L)
o = np.array(out).astype(float); fade = 60
for i in range(fade): o[bh - fade + i, :, :3] = o[bh - fade + i, :, :3] * (1 - i / fade) + 255 * (i / fade)
o[bh:, :, :3] = 255
out = finish(Image.fromarray(o.astype(np.uint8)), grain=2.0, vignette=0.0, ca=0.0006)
d = ImageDraw.Draw(out); y = bh + 90; x0, x1 = 520, 1880
d.line([(x0, y), (x1, y)], fill=GREY, width=7); d.polygon([(x0 - 44, y), (x0 + 16, y - 24), (x0 + 16, y + 24)], fill=GREY)
f = ImageFont.truetype(F, 44); t = 'wave crest travels this way'; w = d.textlength(t, font=f); d.text(((x0 + x1) / 2 - w / 2, y + 40), t, font=f, fill=GREY)
out.save('%s_elevation_wave_trail.png' % V)
hs = [finish(Image.open('frames/%s_hero_theta%03d.png' % (V, t)), seed=t) for t in (0, 90, 180, 270)]
S = hs[0].size[0]; box = (int(S * .05), int(S * .02), int(S * .95), S)
P = 1400; ph = int(P * (box[3] - box[1]) / (box[2] - box[0])); pad = 60
G = Image.new('RGB', (2 * P + 3 * pad, 2 * (ph + 120) + pad), (255, 255, 255)); d = ImageDraw.Draw(G); f = ImageFont.truetype(F, 48)
labs = ['start (camshaft 0°)', '1/4 turn later (90°)', '1/2 turn later (180°)', '3/4 turn later (270°)']
for k, (h, lab) in enumerate(zip(hs, labs)):
    x = pad + (k % 2) * (P + pad); y = pad + (k // 2) * (ph + 120)
    G.paste(h.crop(box).resize((P, ph), Image.LANCZOS), (x, y)); w = d.textlength(lab, font=f); d.text((x + P / 2 - w / 2, y + ph + 30), lab, font=f, fill=GREY)
G.save('%s_on_four_moments.png' % V)
print('composed', V)
