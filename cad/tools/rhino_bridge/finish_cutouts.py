"""Wave Box cut-outs from IMG_4873 (HDR original, tone-mapped by AVFoundation). Vision mask refined with a guided filter
so the edge follows the photo, then a transparent PNG and a paper #F4F1EA version with contact + soft shadows."""
import sys, glob, os
import numpy as np
from PIL import Image, ImageFilter
out = sys.argv[1]
names = {'00.35': 'a_left', '00.95': 'b_left_mid', '01.35': 'c_three_quarter', '02.05': 'd_front_right', '02.65': 'e_right'}

def box(a, r):
    c = np.cumsum(np.cumsum(np.pad(a, ((r + 1, r), (r + 1, r)), mode='edge'), 0), 1)
    return (c[2 * r + 1:, 2 * r + 1:] - c[:-2 * r - 1, 2 * r + 1:] - c[2 * r + 1:, :-2 * r - 1] + c[:-2 * r - 1, :-2 * r - 1]) / (2 * r + 1) ** 2

def guided(I, p, r, eps):
    mI, mp = box(I, r), box(p, r)
    a = (box(I * p, r) - mI * mp) / (box(I * I, r) - mI * mI + eps)
    b = mp - a * mI
    return box(a, r) * I + box(b, r)

def vblur(a, s):
    k = np.exp(-0.5 * (np.arange(-3 * s, 3 * s + 1) / s) ** 2); k /= k.sum()
    return np.apply_along_axis(lambda c: np.convolve(c, k, 'same'), 0, a)

for p in sorted(glob.glob('pick/*_cut.png')):
    t = p.split('f_')[1][:5]; nm = 'wavebox_cutout_%s_IMG4873_%ss' % (names[t], t)
    src = np.asarray(Image.open(p.replace('_cut', '')).convert('RGB'), float) / 255
    m = np.asarray(Image.open(p).getchannel('A'), float) / 255
    m = (np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), float) / 255 > 0.5).astype(float)
    a = np.zeros_like(m)
    for ch in range(3):
        a += guided(src[..., ch], m, 6, 1e-3) / 3
    a = np.clip((a - 0.3) / 0.4, 0, 1)
    rgba = np.dstack([src * 255, a * 255]).astype(np.uint8)
    im = Image.fromarray(rgba)
    x0, y0, x1, y1 = Image.fromarray((a * 255).astype(np.uint8)).point(lambda v: 255 if v > 20 else 0).getbbox()
    im = im.crop((x0 - 50, y0 - 90, x1 + 50, y1 + 70)); im.save(os.path.join(out, nm + '.png'))
    A = np.asarray(im.getchannel('A'), float) / 255
    def drop(dy, s, strength):
        sh = np.roll(A, dy, 0); sh[:dy] = 0
        sh = vblur(sh, s)
        sh = np.asarray(Image.fromarray((np.clip(sh, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(1, s // 3))), float) / 255
        return sh * strength
    sh = np.clip(drop(4, 3, 0.75) + drop(14, 12, 0.35), 0, 0.85) * (1 - A)
    bg = np.ones(A.shape + (3,)) * np.array([244, 241, 234], float)
    bg = bg * (1 - sh[..., None]) + np.array([95, 84, 70]) * sh[..., None]
    rgb = np.asarray(im.convert('RGB'), float)
    Image.fromarray((bg * (1 - A[..., None]) + rgb * A[..., None]).astype(np.uint8)).save(os.path.join(out, nm + '_paper.jpg'), quality=95)
    print(nm, im.size)
