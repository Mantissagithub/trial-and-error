"""the workshop without the shelf: shots a, h, i, o of scene 4, graded.  python3 fix2/lamp4.py one|two|<function of o>  -> fix2/raw/lamp<shot>_###.png"""
import os, sys, cv2, numpy as np
F2 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(F2); fn = sys.argv[1]; sys.argv = sys.argv[:1]; sys.path[:0] = [A, A + "/s4"]
import cut as K, post; from simple import simple
rd0 = K.rd; K.rd = lambda n: rd0(n + "_lamp" if n in ("bench", "hoodie_a", "hoodie_b") else n)
K.LEN = {k: v if k in "ahio" else 2 for k, v in K.LEN.items()}
def save(k, i, f):
    if k not in "ahio": return
    o = (np.clip(f, 0, 1) * 255).astype(np.uint8).astype(np.float32) / 255; f = simple(o) * post.V; f[:60] = 0; f[-60:] = 0; cv2.imwrite(f"{F2}/raw/lamp{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
K.save = save; getattr(K, fn)()
