"""Photographic finish for Wave Box renders: lateral colour fringing, soft vignette, fine film grain.
Usage: python3 photo_finish.py in.png out.png [--grain 2.4] [--vignette 0.08] [--ca 0.0009]
Writes RGB. Never overwrites the input (refuses if in == out).
"""
import sys, argparse
import numpy as np
from PIL import Image, ImageFilter

def finish(im, grain=2.4, vignette=0.08, ca=0.0009, seed=0):
    im = im.convert('RGB'); w, h = im.size
    r, g, b = im.split()
    def scale(ch, s):   # radial scale about the centre: lateral chromatic aberration
        nw, nh = int(round(w * s)), int(round(h * s))
        big = ch.resize((nw, nh), Image.BICUBIC)
        x0, y0 = (nw - w) // 2, (nh - h) // 2
        if s >= 1: return big.crop((x0, y0, x0 + w, y0 + h))
        out = Image.new('L', (w, h), 255); out.paste(big, (-x0, -y0)); return out
    a = np.dstack([np.asarray(scale(r, 1 + ca), float), np.asarray(g, float), np.asarray(scale(b, 1 - ca), float)])
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    rr = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2
    a *= (1 - vignette * np.clip(rr, 0, 2) / 2)[..., None]
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h, w))
    n = np.asarray(Image.fromarray(np.clip(n * 40 + 128, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.55)), float)
    n = (n - n.mean()) / (n.std() + 1e-6)
    lum = a.mean(2) / 255.0
    amp = grain * (0.6 + 0.8 * (1 - lum))          # film grain shows more in the mid and dark tones
    a += (n * amp)[..., None] + rng.normal(0, 0.35, a.shape)   # plus a little chroma noise
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('inp'); p.add_argument('out')
    p.add_argument('--grain', type=float, default=2.4); p.add_argument('--vignette', type=float, default=0.08)
    p.add_argument('--ca', type=float, default=0.0009)
    o = p.parse_args()
    if o.inp == o.out: sys.exit('refusing to overwrite the input')
    finish(Image.open(o.inp), o.grain, o.vignette, o.ca).save(o.out)
    print('wrote', o.out)
