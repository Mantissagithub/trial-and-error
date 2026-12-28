"""last pass over every frame of the film: the colour rule, a soft vignette, cinema bars.  python3 post.py 1 2 3 4"""
import cv2, glob, os, sys, numpy as np
from multiprocessing import Pool
from simple import simple
cv2.setNumThreads(1); A = os.path.dirname(os.path.abspath(__file__)); RAW = {"1": ["co/raw/a", "co/raw/c", "co/raw/d", "co/raw/e", "co/raw/f"], "2": ["s2/raw/"], "3": ["s3/raw/"], "4": ["s4/raw/"], "5": ["s5/raw/"], "2b": ["sj/raw/"], "6": ["s6/raw/"], "7": ["s7/raw/"], "8": ["s8/raw/"], "9": ["s9/raw/"], "10": ["s10/raw/"], "11": ["s11/raw/"], "12": ["s12/raw/"], "13": ["s13/raw/"], "14": ["s14/raw/"]}; BAR = 60
yy, xx = np.mgrid[0:1080, 0:1920].astype(np.float32); r = np.hypot((xx - 960) / 960, (yy - 540) / 540); t = np.clip((r - .8) / .75, 0, 1); V = (1 - .22 * t * t * (3 - 2 * t))[..., None]
def blush(o, f):  # roku's cheeks are pure magenta in the raw frames, nothing else in the film is
    m = np.clip((np.minimum(o[..., 0], o[..., 2]) - o[..., 1] - .22) / .30, 0, 1)[..., None]; return f * (1 - m) + np.float32([.56, .50, 1.]) * np.clip(np.maximum(o[..., 0], o[..., 2]) * 1.1, 0, .98)[..., None] * m
def tee(o, f):  # his spider shirt keeps its red in scene 6, a little darker than drawn
    h = cv2.cvtColor(o, cv2.COLOR_BGR2HSV); u = np.abs((h[..., 0] + 180) % 360 - 180); m = (np.clip((13 - u) / 5, 0, 1) * np.clip((h[..., 1] - .62) / .14, 0, 1) * np.clip((h[..., 2] - .10) / .12, 0, 1))[..., None]; g = o.mean(2, keepdims=True); return f * (1 - m) + (g + (o - g) * .82) * .92 * m
def denim(o, f):  # his denim shirt in scene 9 keeps some of its blue
    h = cv2.cvtColor(o, cv2.COLOR_BGR2HSV); m = (np.clip((h[..., 0] - 203) / 5, 0, 1) * np.clip((229 - h[..., 0]) / 5, 0, 1) * np.clip((h[..., 1] - .42) / .10, 0, 1) * np.clip((h[..., 2] - .24) / .08, 0, 1))[..., None]; m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; g = o.mean(2, keepdims=True); return f * (1 - m) + (g + (o - g) * .62) * .90 * m
def rust(o, f):  # his corduroy shirt in scene 12 keeps some of its red
    h = cv2.cvtColor(o, cv2.COLOR_BGR2HSV); m = (np.clip((h[..., 0] - 4) / 3, 0, 1) * np.clip((19.5 - h[..., 0]) / 4, 0, 1) * np.clip((h[..., 1] - .66) / .10, 0, 1) * np.clip((h[..., 2] - .12) / .08, 0, 1) * np.clip((.72 - h[..., 2]) / .1, 0, 1)); m = cv2.GaussianBlur(m, (0, 0), 1.)[..., None]; g = o.mean(2, keepdims=True); return f * (1 - m) + (g + (o - g) * .66) * .92 * m
def one(a): src, dst = a; o = cv2.imread(src).astype(np.float32) / 255; f = o if 's13/raw' in src or 's14/raw' in src else simple(o); f = (blush(o, tee(o, f)) if "s6/raw" in src else blush(o, f) if "s7/raw" in src or "sj/raw" in src or "s8/raw" in src or "s9/raw" in src or "s10/raw" in src or "s11/raw" in src or "s12/raw" in src else f); f = denim(o, f) if "s9/raw" in src and os.path.basename(src)[2] in "aohkg" else f; f = rust(o, f) if "s12/raw" in src and (os.path.basename(src)[2] == "e" or "7t_000" <= os.path.basename(src)[1:7] < "7t_036") else f; f = (f) * V; f[:BAR] = 0; f[-BAR:] = 0; cv2.imwrite(dst, (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == "__main__":
    for s in sys.argv[1:]:
        out = f"{A}/graded/{s}"; os.makedirs(out, exist_ok=True); [os.remove(p) for p in glob.glob(out + "/*.png")]; P = [p for k in RAW[s] for p in sorted(glob.glob(f"{A}/{k}*.png"))]
        with Pool(4) as pool: pool.map(one, [(p, f"{out}/{i:04d}.png") for i, p in enumerate(P)], 4)
        print("scene", s, len(P), "frames")
