"""the generated lettering -> clean outlines for blender: the slash is closed again, stray slivers go, every letter alone, error cut in two along the same line. -> title/letters.json"""
import cv2, json, os, numpy as np
from skimage.measure import find_contours
from shapely.geometry import Polygon
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M, B, GAP = -.1315, 875.54, 7.; yy, xx = np.mgrid[0:1152, 0:2048].astype(np.float32); nl = np.hypot(M, 1); n = np.array([-M, 1]) / nl; dist = (yy - M * xx - B) / nl
g = np.clip((cv2.imread("../../title_gen/logo_simple.png")[..., 2].astype(np.float32) - 12) / 214, 0, 1); lime = cv2.dilate(((cv2.imread("../../title_gen/logo_simple.png")[..., 0] < 90) & (g > .4)).astype(np.uint8), np.ones((9, 9))) > 0; g[lime] = 0
low = g[500:].copy(); err = np.zeros_like(g); err[505:] = g[505:]; a, b = [cv2.warpAffine(err * (dist < 0) if q else err * (dist > 0), np.float32([[1, 0, 0], [0, 1, 0]]), (2048, 1152)) for q in (1, 0)]
def slid(s, im): return cv2.warpAffine(im, np.float32([[1, 0, n[0] * GAP - s / nl], [0, 1, n[1] * GAP - s * M / nl]]), (2048, 1152))
up = slid(7.5, a); w = np.maximum(up, err * (dist > 0))
s = cv2.morphologyEx(w, cv2.MORPH_CLOSE, np.ones((9, 1))); w = np.where(np.abs(dist - 2) < 12, s, w); o = cv2.morphologyEx(w, cv2.MORPH_OPEN, np.ones((27, 1))); w = np.where(np.abs(dist - 2) < 16, o, w)
cv2.fillPoly(w, [np.int32([(367, 795), (530, 795), (530, 833), (355, 833)])], 0.)
# the narrow band round the old slash is drawn new: the edges above and below it are joined in a straight line
b_ = (w > .5).astype(np.uint8); sd = cv2.GaussianBlur(cv2.distanceTransform(b_, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - b_, cv2.DIST_L2, 5), (0, 0), 1.); lo, hi, SLANT = -15., 21., -.196
at = lambda d: cv2.remap(sd, (xx + (d - dist) * SLANT).astype(np.float32), (yy + (d - dist) * (1 + SLANT * M)).astype(np.float32), cv2.INTER_LINEAR); t = np.clip((dist - lo) / (hi - lo), 0, 1); new = np.clip(at(lo) * (1 - t) + at(hi) * t + .5, 0, 1); inb = (dist > lo) & (dist < hi) & (yy > 505)
arm = (xx > 330) & (xx < 531) & (yy > 700); new = np.where(arm, np.maximum(np.clip(365 - (yy - 770) * .238 - xx + .5, 0, 1), np.clip(yy - 833, 0, 1) * (xx < 526 - (yy - 833) * .2)), new); w = np.where(inb, new, w).astype(np.float32)
def shapes(im):
    rings = [r[:, ::-1] for r in find_contours(cv2.GaussianBlur(im, (0, 0), 1.7), .5) if len(r) > 60]; P = sorted((Polygon(r).buffer(0) for r in rings), key=lambda p: -p.area); out = []
    for p in P:
        host = next((k for k, q in enumerate(out) if q.contains(p.representative_point())), None)
        if host is None: out.append(p)
        else: out[host] = out[host].difference(p)
    return [p.simplify(.15) for p in out if p.area > 800]
top = np.zeros_like(g); top[:505] = g[:505]; T, E = shapes(top), shapes(w); key = lambda p: p.centroid.x; T.sort(key=key); E.sort(key=key); print(len(T), len(E), [round(p.area) for p in E]); assert len(T) == 8 and len(E) == 5
half = lambda s: Polygon([(-500, M * -500 + B + 3), (2500, M * 2500 + B + 3), (2500, 3000 * s), (-500, 3000 * s)]).buffer(0)
ring = lambda p: [[[round(x, 2), round(y, 2)] for x, y in r.coords[:-1]] for r in (p.exterior, *p.interiors)]; parts = lambda p: [q for q in getattr(p, "geoms", [p]) if q.area > 60]
out = dict(cut=[M, B + 3], eyes=[[1295.3, 764.9, 18.4], [1354.5, 764.9, 18.4]], top=[[ring(q) for q in parts(p)] for p in T], up=[[ring(q) for q in parts(p.intersection(half(-1)))] for p in E], low=[[ring(q) for q in parts(p.intersection(half(1)))] for p in E]); json.dump(out, open("letters.json", "w"))
v = np.zeros((1152, 2048, 3), np.uint8) + np.uint8([13, 4, 6])
for k, c in (("top", (226, 235, 241)), ("up", (226, 235, 241)), ("low", (180, 200, 255))):
    for L in out[k]:
        for sh in L: cv2.fillPoly(v, [np.int32(np.array(r) * 16) for r in sh], c, cv2.LINE_AA, 4)
cv2.imwrite("/tmp/film/tr.png", v[240:980, 180:1880])
