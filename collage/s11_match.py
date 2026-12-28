"""the new hand with the colours of the first drawing and its own eyebrow back"""
import cv2, numpy as np
r = lambda n: cv2.imread(f"s11_titan/{n}.png").astype(np.float32)
g, c, o = r("laugh_hand_g"), r("laugh_arm_c"), r("laugh_old_arm")
box = np.zeros(g.shape[:2], bool); box[160:990, 130:640] = 1; box[1000:1140, 100:1900] = 1; box[420:990, 1000:1930] = 1  # where nothing was drawn again
def match(a):  # a smooth colour curve, learned where both pictures show the same thing
    F = lambda p: np.stack([np.ones(len(p)), *p.T, *(p ** 2).T, p[:, 0] * p[:, 1], p[:, 1] * p[:, 2], p[:, 0] * p[:, 2]], 1); x, y = a[box] / 255, o[box] / 255; k = np.abs(x - y).max(1) < .22; x, y = x[k][::7], y[k][::7]
    w = np.linalg.lstsq(F(x), y, rcond=None)[0]; return np.clip((F(a.reshape(-1, 3) / 255) @ w).reshape(a.shape) * 255, 0, 255)
sk = lambda a: a[455:500, 560:590].reshape(-1, 3).mean(0).round()
G, C = match(g), match(c); print("cheek bgr: first", sk(o), "new", sk(g), "matched", sk(G))
m = np.zeros(g.shape[:2], np.float32); m[342:368, 530:620] = 1; m = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]; cv2.imwrite("s11_titan/laugh.png", (G * (1 - m) + C * m).round().astype(np.uint8))
