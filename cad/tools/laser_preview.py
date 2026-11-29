"""Flat PNG preview of a laser SVG made by laser_gen.py: wood background = sheet, black = engrave, red = cut, blue = score."""
import re, sys
from PIL import Image, ImageDraw, ImageChops
src, dst = sys.argv[1], sys.argv[2]
s = open(src).read()
W, H = (float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
S = float(sys.argv[3]) if len(sys.argv) > 3 else 4.0  # px per mm
img = Image.new('RGB', (int(W * S) + 1, int(H * S) + 1), (232, 214, 178))
dr = ImageDraw.Draw(img)
def polys(d):
    out = []
    for m in re.finditer(r'M([^MZ]+)(Z?)', d):
        nums = [float(v) for v in re.findall(r'-?[\d.]+', m.group(1))]
        out.append(([(nums[i] * S, nums[i + 1] * S) for i in range(0, len(nums), 2)], m.group(2) == 'Z'))
    return out
groups = re.findall(r'<g id="(\w+)"[^>]*>(.*?)</g>', s, re.S)
for gid, body in groups:
    for d in re.findall(r'd="([^"]*)"', body):
        ps = polys(d)
        if gid.startswith('engrave'):
            # nonzero fill: draw outer loops (CCW in y-up = CW here) black, holes (opposite) background
            mask = Image.new('1', img.size, 0)
            for p, _ in ps:   # even-odd
                t = Image.new('1', img.size, 0); ImageDraw.Draw(t).polygon(p, fill=1)
                mask = ImageChops.logical_xor(mask, t)
            img.paste((30, 20, 10), mask=mask.convert('L'))
        else:
            col = (220, 0, 0) if gid.startswith('cut') else (0, 60, 230)
            for p, closed in ps:
                dr.line(p + ([p[0]] if closed else []), fill=col, width=2)
dr.rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], outline=(120, 100, 70), width=3)
img.save(dst)
print(dst, img.size)
