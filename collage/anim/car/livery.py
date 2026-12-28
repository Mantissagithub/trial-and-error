"""paints the side of the car, seen from the left. no words on it, only the colours. -> car/livery.png, car/wing.png"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
C = os.path.dirname(os.path.abspath(__file__)); W, H = 5900, 1150; X = lambda x: (x + 2.9) * 1000; Z = lambda z: (1.15 - z) * 1000
F = lambda n, z: ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{n}.otf", z); S, T, B, G = (206, 210, 216), (0, 200, 180), (40, 39, 49), (74, 73, 88)
im = Image.new("RGB", (W, H), B); d = ImageDraw.Draw(im)
cur = lambda x0, x1, n=40: [(X(x0 + (x1 - x0) * (3 * u * u - 2 * u ** 3)), Z(1.15 * u)) for u in np.linspace(0, 1, n)]
d.polygon(cur(1.42, .20) + [(W, 0), (W, H)], fill=S)  # silver runs out in a long slant
for o, w, c in ((0, 44, T), (-95, 16, T), (-140, 8, S)): d.line([(x + o, z) for x, z in cur(1.42, .20)], fill=c, width=w)
sw = [(X(x), Z(z)) for x, z in ((.16, .215), (-.5, .175), (-1.1, .20), (-1.6, .27), (-2.3, .36))]; d.line(sw, fill=T, width=22, joint="curve"); d.line([(x, z - 34) for x, z in sw], fill=(150, 154, 164), width=7, joint="curve")
sw = [(X(x), Z(z)) for x, z in ((-.52, .985), (-.95, .885), (-1.45, .72), (-2.0, .50), (-2.4, .40))]; d.line(sw, fill=T, width=30, joint="curve")
im.save(C + "/livery.png")
im = Image.new("RGB", (1200, 700), B); d = ImageDraw.Draw(im); d.polygon([(0, 0), (1200, 0), (1200, 95), (0, 150)], fill=T); im.save(C + "/wing.png")
