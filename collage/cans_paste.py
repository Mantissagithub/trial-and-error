import cv2, os, shutil, numpy as np
A, B = "s04_workshop/final/", "s06_replied/final/"; J = [(A + "typing", "typing", (740, 1640)), (B + "notice", "typing", (740, 1640)), (B + "lean", "typing", (740, 1640)), (B + "work_low", "work_low", (560, 1660)), (B + "desk_low", "desk_low", (240, 0))]
def src(f):
    b = f"clean/before/{os.path.basename(f)}_mug.png"
    if not os.path.exists(b): shutil.copy(f + ".png", b)
    return cv2.imread(b)[..., :3].astype(np.float32)
for f, c, (y0, x0) in J:
    a, n = src(f), cv2.imread(f"clean/cans/{c}.png")[..., :3].astype(np.float32); d = cv2.GaussianBlur(np.abs(a - n).max(2), (0, 0), 4); m = (d > 26).astype(np.uint8); k = np.zeros_like(m); k[y0:, x0:] = 1
    if c == "desk_low": k[:] = 0; k[240:560, 60:240] = 1
    m = cv2.morphologyEx(m * k, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); q, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [j for j in range(1, q) if st[j, 4] > 2500]).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((13, 13), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]; cv2.imwrite(f + ".png", (a * (1 - m) + n * m + .5).astype(np.uint8)); print(f, (m > .5).mean().round(3))
