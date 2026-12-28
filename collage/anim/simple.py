"""the film's colour rule, applied to every frame of every scene: indigo dark, warm light, lime for ideas. everything else goes quiet"""
import cv2, numpy as np
HUE = np.float32([0, 4, 8, 14, 22, 28, 32, 36, 44, 50, 58, 80, 100, 110, 122, 130, 140, 160, 172, 180])     # opencv hue
SAT = np.float32([.30, .45, .80, .82, .76, .62, .70, .95, .95, .70, .25, .12, .18, .42, .48, .36, .16, .10, .16, .30])  # how much colour survives
SHIFT = np.float32([4, 4, 2, 0, 0, -2, 0, 2, 0, 0, 40, 30, 14, 6, -4, -10, -20, 0, 6, 4])                                    # where it leans
LUT_S = np.interp(np.arange(180), HUE, SAT).astype(np.float32); LUT_H = np.interp(np.arange(180), HUE, SHIFT).astype(np.float32)
def simple(f, k=1.):
    f = np.clip(f, 0, 1).astype(np.float32); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h = np.clip(hsv[..., 0] / 2, 0, 179).astype(np.int32); hsv[..., 1] *= 1 - k + k * LUT_S[h]; hsv[..., 0] = (hsv[..., 0] + 2 * k * LUT_H[h]) % 360
    o = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR); y0, y1 = [i @ np.float32([.114, .587, .299]) for i in (f, o)]; return np.clip(o * np.clip((y0 + .02) / (y1 + .02), .6, 1.25)[..., None], 0, 1)  # brightness stays, only colour leaves
