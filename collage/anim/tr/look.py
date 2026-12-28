"""python3 tr/look.py out.jpg 1 5 12 ..  one bridge, only these frames"""
import os, sys, subprocess, cv2, numpy as np
o, k, L = sys.argv[1], sys.argv[2], list(map(int, sys.argv[3:])); sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bridge as S
S.frames = lambda _: L; os.makedirs(S.R, exist_ok=True); getattr(S, "b" + k)(); r = [cv2.resize(cv2.imread(f"{S.R}/{k}_{i:03d}.png"), (640, 360), interpolation=cv2.INTER_AREA) for i in L]
[cv2.putText(a, f"{k}:{i}", (6, 24), 0, .7, (80, 255, 255), 2) for a, i in zip(r, L)]; r += [r[0] * 0] * (-len(r) % 4); cv2.imwrite("/tmp/film/" + o, np.vstack([np.hstack(r[q:q + 4]) for q in range(0, len(r), 4)]))
