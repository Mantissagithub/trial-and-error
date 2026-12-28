"""takes only the emptied patches of desk from clean/, keeps every other pixel of the finished drawing. originals stay in clean/before/"""
import cv2, os, shutil, numpy as np
D = dict(bench="s04_workshop", tune="s04_workshop", muon="s04_workshop", hoodie_a="s04_workshop", typing="s04_workshop", asleep="s05_duel", king="s05_duel", tune_c="s04_workshop", hoodie_b="s04_workshop", typing_b="s04_workshop"); TWIN = dict(tune_c="tune", hoodie_b="hoodie_a", typing_b="typing"); os.makedirs("clean/before", exist_ok=True)
def src(n):
    b = f"clean/before/{n}.png"
    if not os.path.exists(b): shutil.copy(f"{D[n]}/final/{n}.png", b)
    return cv2.imread(b)[..., :3]
for n in D:
    t = TWIN.get(n, n); a, c = src(t), cv2.imread(f"clean/{t}.png")[..., :3]; d = cv2.GaussianBlur(cv2.absdiff(a, c).max(2).astype(np.float32), (0, 0), 4); m = (d > 34).astype(np.uint8); m[:380 if n == "asleep" else 620] = 0; k, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)))
    m = np.isin(lab, [j for j in range(1, k) if st[j, 4] > 2500]).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, cv2.getStructuringElement(2, (31, 31))).astype(np.float32), (0, 0), 4)[..., None]; o = src(n)
    if n != t: own = cv2.GaussianBlur(cv2.absdiff(a, o).max(2).astype(np.float32), (0, 0), 5); print(n, "twin differs inside the patch: %.4f" % ((own > 40) & (m[..., 0] > .5)).mean())
    f = (o * (1 - m) + c * m); cv2.imwrite(f"{D[n]}/final/{n}.png", (f + .5).astype(np.uint8)); print(n, "patched %.3f" % (m > .5).mean())
