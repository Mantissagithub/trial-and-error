"""only the shirt and the elbows come from the new drawings, the rest stays pixel for pixel. typing gets all seven hand poses. -> s06_replied/tee/final/"""
import cv2, os, numpy as np
T = "s06_replied/tee/"; O = T + "final/"; os.makedirs(O, exist_ok=True); rd = lambda p: cv2.imread(p)[..., :3].astype(np.float32)
def paste(a, n, box):
    d = cv2.GaussianBlur(np.abs(a - n).max(2), (0, 0), 4); k = np.zeros(d.shape, np.uint8); x0, y0, x1, y1 = box; k[y0:y1, x0:x1] = 1; m = cv2.morphologyEx((d > 20).astype(np.uint8) * k, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); q, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [j for j in range(1, q) if st[j, 4] > 3000]).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]; h = cv2.cvtColor(n / 255, cv2.COLOR_BGR2HSV); q = np.clip((h[..., 0] - 308) / 14, 0, 1) * np.clip((h[..., 1] - .34) / .16, 0, 1) * (h[..., 0] < 359); h[..., 0] += q * (358 - h[..., 0]); h[..., 1] += q * np.maximum(0, .86 - h[..., 1]); n = cv2.cvtColor(h, cv2.COLOR_HSV2BGR) * 255  # the blue lit sleeve stays red, or the colour rule turns it grey
    print(round(float(m.mean()), 3)); return a * (1 - m) + n * m
def out(n, f): cv2.imwrite(O + n + ".png", (f + .5).clip(0, 255).astype(np.uint8))
out("notice", paste(rd("s06_replied/final/notice.png"), rd(T + "notice.png"), (240, 340, 1200, 980)))
out("lean", paste(rd("s06_replied/final/lean.png"), rd(T + "lean.png"), (240, 480, 1120, 960)))
out("work_low", paste(rd("s06_replied/final/work_low.png"), rd(T + "work_low.png"), (900, 280, 1720, 760)))
b = rd("s04_workshop/typing/pose_0.png"); s = paste(b, rd(T + "typing.png"), (240, 340, 1170, 960))
hand = np.zeros(b.shape[:2], np.float32); cv2.fillPoly(hand, [np.int32([(700, 985), (735, 880), (790, 872), (850, 828), (920, 815), (985, 818), (1040, 850), (1075, 960), (1060, 990)])], 1.); hand = cv2.GaussianBlur(hand, (0, 0), 2)[..., None]
for i in range(7):
    p = rd(f"s04_workshop/typing/pose_{i}.png"); m = cv2.GaussianBlur(cv2.dilate((np.abs(p - b).max(2) > 6).astype(np.float32), np.ones((5, 5))), (0, 0), 1.5)[..., None]; out(f"pose_{i}", s * (1 - m) + p * m)
