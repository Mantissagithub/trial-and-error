"""grades last/*/raw and says where in the clip each shot sits (it must match the film everywhere but the repair)"""
import cv2, glob, os, sys, json, numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A); os.chdir(A); import post; from multiprocessing import Pool
SH = [("5", "s5", "g", 0, 56, 546), ("5", "s5", "l", 124, 132, 964), ("5", "s5", "l", 152, 176, 964), ("11a", "s11", "01s", 30, 48, 0), ("11a", "s11", "02h", 0, 41, 48), ("13a", "s13", "06f", 60, 88, 286), ("14c", "s14", "07g", 0, 96, 0), ("14c", "s14", "08h", 0, 96, 96)]
def src(s, k, i): return f"last/{s}/raw/{k}_{i:03d}.png"
def dst(s, k, i): return f"last/fin/{s}_{k}_{i:03d}.png"
if __name__ == "__main__":
    L = [(src(s, k, i), dst(s, k, i)) for c, s, k, a, b, o in SH for i in range(a, b)]; print(len(L), "frames, missing", [p for p, _ in L if not os.path.exists(p)][:3]); os.makedirs("last/fin", exist_ok=True)
    with Pool(4) as p: p.map(post.one, L, 8)
    small = lambda f: cv2.resize(f, (240, 135), interpolation=cv2.INTER_AREA).astype(np.float32); V = {}
    for c in {q[0] for q in SH}:
        v = cv2.VideoCapture(f"out/cut/{c}.mp4"); V[c] = []
        while (r := v.read())[0]: V[c].append(small(r[1]))
    R = []
    for c, s, k, a, b, o in SH:
        n = {i: small(cv2.imread(dst(s, k, i))) for i in range(a, b)}; e = {}
        for q in range(-60, len(V[c]) - b):
            if q + a >= 0: e[q] = np.mean([np.median(abs(n[i] - V[c][q + i])) + abs(n[i] - V[c][q + i]).mean() for i in range(a, b, 5)])
        q = min(e, key=e.get); d = [abs(n[i] - V[c][q + i]).mean() for i in range(a, b)]; print(c, k, a, b, "guess", o, "found", q, "difference", round(np.mean(d), 2), "worst", round(max(d), 2), "next best", round(sorted(e.values())[1] - e[q], 2)); R.append((c, s, k, a, b, q))
    json.dump(R, open("last/where.json", "w"))
