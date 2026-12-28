"""his lantern stays on the october desk, blown out. paints it into the drawing and renders shots o, p, k of scene 10 again, graded.  python3 fix2/lamp10.py [o p k]  -> fix2/raw/desk<shot>_###.png"""
import os, sys, cv2, numpy as np
F2 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(F2); args = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path[:0] = [A]
LX_, LY_, LK = 628, 978, .186  # middle of its foot on the table, size
def crop(): a = cv2.imread(A + "/../s09_vault/lantern.png", -1); y, x = np.nonzero(a[..., 3] > 127); return a[y.min():y.max() + 1, x.min():x.max() + 1]
def off(a):  # no flame, dark glass
    a = a.copy(); y, x = np.mgrid[:a.shape[0], :a.shape[1]]; g = ((x - 262) / 158.) ** 2 + ((y - 685) / 150.) ** 2 < 1; q = a[..., :3]; fl = g & (np.hypot((x - 262) / 1., (y - 725) / 1.35) < 72) & (q[..., 2] > 200); q[:] = cv2.inpaint(q, cv2.dilate(fl.astype(np.uint8), np.ones((7, 7))), 5, cv2.INPAINT_TELEA)
    f = q.astype(np.float32); hi = np.clip((f[..., 0] - 110) / 60, 0, 1)[..., None]; gr = f.mean(2, keepdims=True); d = f * .22 + gr * np.float32([.24, .20, .18]); m = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 3)[..., None]; f = f * (1 - m) + (d * (1 - hi) + f * .55 * hi) * m; return np.dstack([f * .80, a[..., 3].astype(np.float32)])
def paint():
    b = cv2.imread(A + "/../s10_shape/typing.png")[..., :3].astype(np.float32); z = b.shape[1] / 1920.; l = off(crop()); al = l[..., 3:] / 255; l = np.dstack([l[..., :3] * al, al]); k = LK * z; M = np.float32([[k, 0, LX_ * z - 262 * k], [0, k, LY_ * z - (l.shape[0] - 6) * k]]); n = 4
    u = cv2.resize(cv2.warpAffine(l, np.float32([[M[0, 0] * n, 0, M[0, 2] * n], [0, M[1, 1] * n, M[1, 2] * n]]), (b.shape[1] * n, b.shape[0] * n), flags=cv2.INTER_AREA), (b.shape[1], b.shape[0]), interpolation=cv2.INTER_AREA)
    y, x = np.mgrid[:b.shape[0], :b.shape[1]]; s = np.exp(-((x / z - LX_ + 6) / 62) ** 2 - ((y / z - LY_ + 1) / 9) ** 2)[..., None] * .75; b = b * (1 - s); return np.clip(b * (1 - u[..., 3:]) + u[..., :3], 0, 255).astype(np.uint8)
if __name__ == "__main__":
    cv2.imwrite(A + "/../s10_shape/typing_lantern.png", paint()); import importlib.util as U, post; s_ = U.spec_from_file_location("m10", A + "/s10/scene.py"); Z = U.module_from_spec(s_); s_.loader.exec_module(Z); from simple import simple
    rd0 = Z.rd; Z.rd = lambda n: rd0("typing_lantern" if n == "typing" and "OLD" not in os.environ else n)
    def save(k, i, f, fade=1.): o = (np.clip(f * Z.VIG * fade, 0, 1) * 255).astype(np.uint8).astype(np.float32) / 255; f = post.blush(o, simple(o)) * post.V; f[:60] = 0; f[-60:] = 0; cv2.imwrite(f"{os.environ.get('OUT', F2 + '/raw')}/desk{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
    Z.save = save; [getattr(Z, q + "_")() for q in args or "opk"]
