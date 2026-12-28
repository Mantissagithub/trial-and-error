"""ink and grade for the maze.  python3 maze/look.py in.png normals.png out.png"""
import cv2, numpy as np, sys
def look(a, n, w=1.):
    a = a.astype(np.float32) / 255; n = n.astype(np.float32) / 255; e = np.max([np.abs(cv2.Sobel(n[..., c], cv2.CV_32F, i, 1 - i, ksize=3)) for c in range(3) for i in (0, 1)], 0); e = np.clip((e - .35) / .7, 0, 1); e = cv2.GaussianBlur(cv2.dilate(e, np.ones((2, 2))), (0, 0), .7)[..., None]
    l = a.max(2, keepdims=True); t = np.clip((l - .035) * 1.25, 0, 1) ** 1.18; q = np.floor(t * 7) / 7 + .5 / 7; t2 = np.where(t > .012, t * .55 + q * .45, t); g = np.clip(a / np.maximum(l, 1e-4) * t2, 0, 1); b = cv2.GaussianBlur(np.clip(g - .66, 0, 1), (0, 0), 14); return np.clip(g * (1 - .86 * np.clip(e * w, 0, 1)) + b * .9, 0, 1)
if __name__ == "__main__": cv2.imwrite(sys.argv[3], (look(cv2.imread(sys.argv[1]), cv2.imread(sys.argv[2])) * 255).astype(np.uint8))
