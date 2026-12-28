"""only the lamp stays: takes the shelf with the globe and the jar off the wall in three drawings. new files *_lamp.png, the old ones are kept"""
import cv2, os, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
F = os.path.dirname(os.path.abspath(__file__)) + "/../../s04_workshop/final/"; L = lambda p, k, x, y: [(x + a / k, y + b / k) for a, b in p]
cap = L([(0, 868), (128, 742), (93, 640), (103, 560), (148, 468), (228, 388), (330, 360), (430, 367), (474, 378), (470, 300), (488, 250), (510, 225), (512, 180), (558, 112), (650, 90), (712, 97), (738, 127), (800, 128), (882, 145), (943, 188), (973, 240), (1022, 392), (1068, 407), (1088, 470), (1149, 622), (1232, 652), (1322, 698)], 6, 240, 250)
hood = [(14, 4), (627, 4), (627, 440), (612, 490), (585, 490), (574, 466), (560, 443)] + [(543, 425), (523, 409), (506, 396), (493, 386), (478, 374)] + cap[::-1] + [(197, 432), (14, 432)]
bench = L([(268, 60), (1520, 60), (1520, 1135), (797, 1135), (791, 1108), (768, 1076), (728, 1056), (686, 1060), (470, 926), (300, 811), (268, 789)], 2, 1288, 0)
def wall(a, polys, seams):  # the paint of the wall flows in from all sides, not from the lamp
    H, W = a.shape[:2]; m = np.zeros((H, W), np.uint8); [cv2.fillPoly(m, [(np.float32(p) * 8).astype(np.int32)], 255, cv2.LINE_8, 3) for p in polys]
    k = 4; q = a.astype(np.float32); hole = m > 0; dark = cv2.dilate((q.max(2) < 45).astype(np.uint8), np.ones((9, 9))) > 0; hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); good = ~hole & ~dark & (hsv[..., 0] > 112) & (hsv[..., 0] < 138) & (q.max(2) < 125)
    good &= cv2.erode(good.astype(np.uint8), np.ones((5, 5))) > 0; w = cv2.resize(good.astype(np.float32), (W // k, H // k), interpolation=cv2.INTER_AREA); s = cv2.resize(cv2.GaussianBlur(q * good[..., None], (0, 0), 3), (W // k, H // k), interpolation=cv2.INTER_AREA) / np.maximum(cv2.resize(cv2.GaussianBlur(good.astype(np.float32), (0, 0), 3), (W // k, H // k), interpolation=cv2.INTER_AREA), 1e-3)[..., None]
    M = cv2.resize(m, (W // k, H // k), interpolation=cv2.INTER_AREA) > 0; ring_ = (cv2.dilate(M.astype(np.uint8), np.ones((5, 5))) > 0) & ~M & (w > .95); U = M | ring_; I = -np.ones(U.shape, int); I[U] = np.arange(U.sum()); r, c, v = [], [], []; n = U.sum(); diag = np.zeros(n)
    for dy, dx in ((0, 1), (1, 0)):
        A, B = I[:U.shape[0] - dy, :U.shape[1] - dx], I[dy:, dx:]; ok = (A >= 0) & (B >= 0)
        if dx: ok[:, [x // k for x in seams]] = False
        i, j = A[ok], B[ok]; r += [i, j]; c += [j, i]; v += [-np.ones(len(i))] * 2; np.add.at(diag, i, 1); np.add.at(diag, j, 1)
    fix = ring_[U].astype(float) * 50; S = coo_matrix((np.concatenate(v + [diag + fix + 1e-6]), (np.concatenate(r + [np.arange(n)]), np.concatenate(c + [np.arange(n)]))), (n, n)).tocsc(); X = splu(S).solve(s[U] * fix[:, None]); g = s.copy(); g[U] = X
    for _ in range(12): e = cv2.blur(U.astype(np.float32), (3, 3)); z = cv2.blur(g * U[..., None], (3, 3)) / np.maximum(e, 1e-6)[..., None]; g = np.where(U[..., None] | (e == 0)[..., None], g, z); U = U | (e > 0)
    o = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR); gr = np.random.default_rng(4).normal(0, 1, (H, W)).astype(np.float32); gr = cv2.GaussianBlur(gr, (0, 0), 1.1); o = o + (gr / gr.std() * 1.0)[..., None]
    f = (m > 0).astype(np.float32); f[400:490, 545:640] *= np.linspace(1, 0, 90)[:, None] if W and polys[0] is hood else 1; f = cv2.GaussianBlur(f, (0, 0), .8)[..., None]; return np.clip(q * (1 - f) + o * f, 0, 255).astype(np.uint8)
for n, p, s in (("hoodie_a", [hood], []), ("hoodie_b", [hood], []), ("bench", [bench], [])): cv2.imwrite(F + n + "_lamp.png", wall(cv2.imread(F + n + ".png"), p, s))
