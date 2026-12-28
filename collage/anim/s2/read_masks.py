"""him, cut out of the six drawings: body.png (head, back, left arm) and arm.png (right arm)"""
import cv2, os, numpy as np
from multiprocessing import Pool
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = A + "/../s02_reading/"; cv2.setNumThreads(1)
BODY = [(0, 0), (585, 0), (612, 130), (606, 250), (560, 330), (545, 390), (592, 398), (588, 480), (535, 545), (440, 700), (345, 705), (330, 790), (420, 860), (470, 885), (545, 830), (548, 760), (575, 670), (610, 620), (660, 590), (700, 560), (735, 548), (790, 552), (830, 590), (825, 660), (770, 780), (830, 768), (858, 800), (840, 830), (760, 895), (650, 925), (600, 985), (660, 1060), (720, 1090), (760, 1120), (900, 1152), (0, 1152)]
ARM = [(1395, 845), (1418, 812), (1470, 775), (1527, 752), (1592, 800), (1634, 862), (1632, 925), (1592, 1000), (1580, 1060), (1590, 1152), (1372, 1152), (1420, 1085), (1452, 1010), (1435, 930), (1400, 872)]
def go(n):
    a = cv2.imread(P + n + "_arm_d.png")[..., :3]; o = []
    for q, (poly, e) in enumerate(((BODY, 13), (ARM, 11))):
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(poly)], 1); big = cv2.dilate(m, np.ones((2 * e + 9,) * 2, np.uint8)); sm = cv2.erode(cv2.copyMakeBorder(m, 40, 40, 40, 40, cv2.BORDER_REPLICATE), np.ones((2 * e + 15,) * 2, np.uint8))[40:-40, 40:-40]
        g = np.where(sm > 0, 1, np.where(m > 0, 3, np.where(big > 0, 2, 0))).astype(np.uint8); x0, y0, w, h = cv2.boundingRect(big); x1, y1 = min(2048, x0 + w + 60), min(1152, y0 + h + 60); x0, y0 = max(0, x0 - 60), max(0, y0 - 60); c = g[y0:y1, x0:x1].copy(); cv2.grabCut(a[y0:y1, x0:x1], c, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); r = np.zeros_like(m); r[y0:y1, x0:x1] = ((c == 1) | (c == 3)).astype(np.uint8)
        dark = (a.max(2) < 62).astype(np.uint8) & big; r = r | (cv2.dilate(r, np.ones((7, 7), np.uint8)) & dark); r = cv2.morphologyEx(cv2.morphologyEx(r, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); k, l, st, _ = cv2.connectedComponentsWithStats(r); r = (l == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); inv = 1 - r; k, l, st, _ = cv2.connectedComponentsWithStats(inv); [r.__setitem__(l == j, 1) for j in range(1, k) if st[j, 4] < 1500]; r = (cv2.GaussianBlur(r.astype(np.float32), (0, 0), 1.1) * 255).astype(np.uint8); cv2.imwrite(f"{A}/s2/read/{n}_{'body' if q == 0 else 'arm'}.png", r); o.append(r)
    m = np.maximum(*o)[..., None] / 255.; return cv2.resize((a * m + np.array([200, 60, 200]) * (1 - m)).astype(np.uint8), (1024, 576), interpolation=cv2.INTER_AREA)
if __name__ == "__main__":
    with Pool(3) as p: G = p.map(go, "jan feb mar apr may1 may2".split())
    cv2.imwrite("/tmp/film/mk.png", np.vstack([np.hstack(G[i:i + 2]) for i in (0, 2, 4)]))
