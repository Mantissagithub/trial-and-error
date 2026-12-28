"""contact sheet of finals: python3 look.py out.jpg img img ..."""
import sys, cv2, numpy as np
def r(p):
    a = cv2.imread(p, -1)
    if a.shape[2] == 4: k = a[..., 3:] / 255.; a = (a[..., :3] * k + np.array([190, 170, 150]) * (1 - k)).astype(np.uint8)
    return cv2.resize(a, (1000, 562), interpolation=3)
im = [r(p) for p in sys.argv[2:]]; im += [im[0] * 0] * (len(im) % 2); cv2.imwrite(sys.argv[1], np.vstack([np.hstack(im[i:i + 2]) for i in range(0, len(im), 2)]))
