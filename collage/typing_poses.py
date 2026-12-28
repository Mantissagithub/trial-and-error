"""the typing hand: two drawn poses, the rest are single fingers of the good drawing turned round their own knuckle. -> s04_workshop/typing/pose_N.png, all identical outside the hand"""
import cv2, numpy as np
T = "s04_workshop/typing/"; base = cv2.imread("s04_workshop/final/typing.png")[..., :3].astype(np.float32); wb = cv2.imread(T + "wide_b.png")[..., :3].astype(np.float32); S = 4; X0, Y0, X1, Y1 = 780, 800, 1090, 990
up = lambda a: cv2.resize(a[Y0:Y1, X0:X1], None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); B = up(base)
FING = [((1003, 846), [(990, 850), (1000, 834), (1018, 842), (1044, 880), (1058, 935), (1052, 950), (1034, 949), (1026, 925), (1021, 893), (1008, 872)]), ((972, 852), [(955, 862), (962, 842), (985, 846), (1019, 893), (1032, 945), (1024, 958), (1004, 956), (994, 930), (980, 893), (966, 872)]),
        ((934, 866), [(917, 882), (924, 856), (946, 860), (977, 900), (990, 948), (984, 964), (962, 963), (950, 930), (935, 900)]), ((886, 893), [(872, 912), (882, 884), (902, 888), (926, 922), (943, 952), (938, 968), (912, 967), (896, 936), (884, 918)])]  # far to near
wc = cv2.imread(T + "wide_c.png")[..., :3].astype(np.float32); skin = lambda q: cv2.dilate(((q[..., 2] > 95) & (q[..., 2] > q[..., 0] + 12)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
def plate():  # the keyboard and the shadow with no hand on it, from whichever drawing shows it
    c, b = wc[Y0:Y1, X0:X1].copy(), wb[Y0:Y1, X0:X1]; sc, sb = skin(c), skin(b); c[sc & ~sb] = b[sc & ~sb]; left = sc & sb; yy, xx = np.mgrid[Y0:Y1, X0:X1]; dark = left & (yy < 938 - .12 * (xx - 900)); c[dark] = np.float32([34, 22, 20]); rest = (left & ~dark).astype(np.uint8); c = cv2.inpaint(c.clip(0, 255).astype(np.uint8), rest, 3, cv2.INPAINT_NS).astype(np.float32); return cv2.resize(c, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
PL = plate(); cv2.imwrite(T + "plate.png", PL)
loc = lambda q: np.int32([((x - X0) * S, (y - Y0) * S) for x, y in q])
def mask(poly, grow=0): m = np.zeros(B.shape[:2], np.uint8); cv2.fillPoly(m, [loc(poly)], 255); return cv2.dilate(m, np.ones((grow, grow), np.uint8)) if grow else m
def pose(ang):  # one angle per finger, far to near. minus = up
    hole = np.zeros(B.shape[:2], np.uint8); [np.maximum(hole, cv2.circle(mask(p, 21), tuple(map(int, loc([(c[0] - 2, c[1] + 6)])[0])), 23 * S, 0, -1), hole) for (c, p), a in zip(FING, ang) if a]; h_ = cv2.GaussianBlur(hole.astype(np.float32) / 255, (0, 0), 1.5)[..., None]; o = B * (1 - h_) + PL * h_
    for (c, p), a in zip(FING, ang):  # redrawn from far to near so the overlaps stay right
        M = cv2.getRotationMatrix2D(tuple(map(float, loc([c])[0])), -a if 0 else a, 1); m = cv2.GaussianBlur(mask(p).astype(np.float32) / 255, (0, 0), 2.0); mm = cv2.warpAffine(m, M, (B.shape[1], B.shape[0]))[..., None]; o = o * (1 - mm) + cv2.warpAffine(B, M, (B.shape[1], B.shape[0]), flags=cv2.INTER_CUBIC) * mm
    f = base.copy(); r = cv2.resize(o, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA); f[Y0:Y1, X0:X1] = r; return f
def drawn(img):  # only the hand of a drawn pose
    d = cv2.GaussianBlur(np.abs(img - base).max(2), (0, 0), 4); m = (d > 18).astype(np.uint8); k = np.zeros_like(m); k[800:985, 740:1080] = 1; m = cv2.morphologyEx(m * k, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]; return base * (1 - m) + img * m
P = [base, drawn(wb), pose((0, 0, 9, 0)), pose((0, 9, 0, 0)), pose((10, 0, 0, 0)), pose((0, 0, 0, 10)), pose((7, 0, 8, 0))]
for i, f in enumerate(P): cv2.imwrite(T + f"pose_{i}.png", f.clip(0, 255).astype(np.uint8))
c = lambda q: cv2.resize(q[790:1000, 720:1100], (800, 442), interpolation=cv2.INTER_CUBIC); cv2.imwrite("/tmp/film/t3.jpg", np.vstack([np.hstack([c(q) for q in P[:3]]), np.hstack([c(q) for q in P[3:6]]), np.hstack([c(P[6]), np.zeros((442, 1600, 3), np.float32)])]))
