"""shots d (desk) and e (3d punch): timing sheets for ./finish, then the punch blur.  mid.py sheets | mid.py post"""
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(A); sys.path.insert(0, "co")
ND, LINES = 58, 44
if sys.argv[1] == "sheets":
    rows = open("shot.txt").read().split("\n")[:ND]; out = []
    for f, r in enumerate(rows):
        c = r.split(); c[2] = f"co/raw/d_{f:03d}.png"
        if f >= LINES: c[0] = f"co/plates/lines_{f // 2 % 4}.png"; c[7] = str(float(c[7]) + {0: .05, 1: .025}.get(f - LINES, 0) + .002 * (f - LINES))
        out.append(" ".join(c))
    pos = {0: (930, 900), 3: (900, 560), 7: (885, 575), 9: (900, 540), 11: (860, 480)}; have = [0, 2, 4, 6, 7, 9, 10, 11]
    for f in range(12):
        q = max(h for h in have if h <= f); k = max(p for p in pos if p <= q); shake = [0, 3, -3][f % 3] if 5 <= f <= 8 else 0; z = 1.04 + {9: .02, 10: .06, 11: .12}.get(f, 0)
        out.append(f"co/plates/room5.png co/punch/{q:03d}.png co/raw/e_{f:03d}.png {pos[k][0]} {pos[k][1]} .8 0 {z} {shake} {-shake} 0 -1 1.25 0 none none 0 0 0 0 0 0")
    open("co/mid.txt", "w").write("\n".join(out) + "\n")
else:
    import cv2, numpy as np
    yy, xx = np.mgrid[0:1080, 0:1920]; m = np.clip((np.hypot((xx - 960) / 960, (yy - 540) / 540) - .45) / .7, 0, 1)[..., None].astype(np.float32)
    for f, s in ((9, .10), (10, .18), (11, .26)):  # room streaks past as he comes at us
        p = f"co/raw/e_{f:03d}.png"; im = cv2.imread(p).astype(np.float32); b = sum(cv2.warpAffine(im, np.float32([[1 + s * k / 13, 0, -960 * s * k / 13], [0, 1 + s * k / 13, -600 * s * k / 13]]), (1920, 1080)) for k in range(14)) / 14; cv2.imwrite(p, im * (1 - m) + b * m)
