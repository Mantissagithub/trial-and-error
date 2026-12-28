"""speed, wind, light and the film's colours for the car.  python3 car/comp.py from to  -> car/fin/###.png"""
import cv2, json, math, os, sys, numpy as np
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(C)); from simple import simple
W, H = 1920, 1080; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); os.makedirs(C + "/fin", exist_ok=True); V_ = 1 - .30 * np.clip(np.hypot((xx - 960) / 1100, (yy - 560) / 640) - .55, 0, 1)[..., None]
bg = np.zeros((H, W, 3), np.float32) + np.float32([.115, .085, .080]); bg += np.exp(-((xx - 420) / 620) ** 2 - ((yy - 210) / 300) ** 2)[..., None] * np.float32([.16, .34, .52]); bg += np.exp(-((xx - 1500) / 760) ** 2 - ((yy - 250) / 260) ** 2)[..., None] * np.float32([.10, .16, .22])
for x in (90, 300, 510, 720): bg *= 1 - .45 * np.exp(-((xx - x - .16 * yy) / 26) ** 2)[..., None]
bg = cv2.GaussianBlur(bg, (0, 0), 12); hom = lambda P: cv2.getPerspectiveTransform(np.float32([p[0] for p in P]), np.float32([p[1] for p in P]))
def smear(img, m, Hs):  # average along the way it moved, only over what really moved
    a = np.zeros_like(img); w = np.zeros((H, W, 1), np.float32); im = img * m
    for h in Hs: a += cv2.warpPerspective(im, h, (W, H), flags=cv2.INTER_LINEAR); w += cv2.warpPerspective(m[..., 0], h, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    return a / np.maximum(w, 1e-3), np.clip(w / len(Hs) * 2, 0, 1)
G = np.random.default_rng(5); STR = G.uniform(0, 1, (46, 5)); SCR = G.uniform(0, 1, (22, 6))
def frame(f):
    J = json.load(open(f"{C}/out/d_{f:03d}.json")); a = cv2.imread(f"{C}/out/d_{f:03d}_ink.png", -1).astype(np.float32) / 255; idm = cv2.imread(f"{C}/out/d_{f:03d}_id.png", -1); i = idm[..., 2].astype(int); al = a[..., 3:]; c = a[..., :3]; solid = idm[..., 3] > 128; v = J["v"]
    road = ((i >= 128) & solid).astype(np.float32); road = cv2.erode(road, np.ones((5, 5)))[..., None]; car = cv2.dilate(((i < 128) & solid).astype(np.uint8), np.ones((5, 5))).astype(np.float32)[..., None]; car = cv2.GaussianBlur(car, (0, 0), .8)[..., None]
    P = hom(J["ground"]); Q = np.linalg.inv(P); n = 25; d = v * .72; Hs = [P @ np.float32([[1, 0, d * (k / (n - 1) - .5)], [0, 1, 0], [0, 0, 1]]) @ Q for k in range(n)]; b, w = smear(c, road, Hs) if v > .05 else (c, road); f_ = bg * (1 - w) + b * w; f_ = np.where(solid[..., None] | (w > .02), f_, bg)
    hor = np.clip((yy - 330) / 210, 0, 1)[..., None]; f_ = f_ * (.55 + .45 * hor) + bg * .45 * (1 - hor)  # far away it is light and dust
    body = c.copy(); wm = ((i >= 121) & (i <= 124) & solid).astype(np.float32)[..., None]
    if v > .12:
        for q in J["wheels"]:
            P = hom(q[:4]); Q = np.linalg.inv(P); r = q[4]; ang = min(1.5, v / r * .8); Hs = [P @ np.float32([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]]) @ Q for t in np.linspace(-ang / 2, ang / 2, 11)]; u = cv2.perspectiveTransform(np.dstack([xx, yy]).reshape(1, -1, 2), Q).reshape(H, W, 2); disc = np.clip((r * .80 - np.hypot(u[..., 0], u[..., 1])) / .03, 0, 1)[..., None] * wm; b, w = smear(c, disc, Hs); k = min(1, (v - .12) * 5); body = body * (1 - disc * k) + b * disc * k
    # light along the upper edges
    ny = idm[..., 1].astype(np.float32) / 255; body = body * 1.05; f_ = f_ * (1 - car) + body * car
    teal = cv2.cvtColor(np.clip(body, 0, 1), cv2.COLOR_BGR2HSV); tm = ((np.abs(teal[..., 0] - 174) < 12) & (teal[..., 1] > .55) & (teal[..., 2] > .2) & (i < 128)).astype(np.float32); tm = cv2.GaussianBlur(tm, (0, 0), .8)[..., None] * car
    s = max(0, v - .15) * 2.2; L = np.zeros((H, W, 3), np.float32)
    for x, y, l, k, z in STR:  # wind
        x0 = ((x * 1.4 - f * (.05 + .07 * k) * (1 + 1.5 * v)) % 1.4 - .2) * W; y0 = 150 + 760 * y; ln = (80 + 460 * l) * min(1.3, s + .1); cv2.line(L, (int(x0), int(y0)), (int(x0 + ln), int(y0 + ln * .10)), (.75 * k, .85 * k, .95 * k), 1 + int(2.4 * z), cv2.LINE_AA)
    f_ = f_ + cv2.GaussianBlur(L, (0, 0), 1.1) * min(.55, s * .6)
    if v > .25:
        for x, y, z, r, k, q in SCR:  # scraps
            x0 = ((x * 1.3 - f * (.07 + .07 * k)) % 1.3 - .15) * W; y0 = 260 + 700 * y + 30 * math.sin(f * .5 + r * 6); g = 7 + 17 * z * z; t = f * (.5 + k) + r * 6; p = np.float32([[-g * 1.8, -g * .6], [g * 1.8, -g * .5], [g * 1.5, g * .6], [-g * 1.6, g * .5]]) @ np.float32([[math.cos(t * .3), .4 * math.sin(t)], [-.3, math.cos(t)]]); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [((p + (x0, y0)) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); m = cv2.blur(m, (1 + 2 * int(12 * z * v * 2), 1))[..., None] * min(1, (v - .25) * 4); f_ = f_ * (1 - m) + np.float32([.70, .82, .90]) * m
    f_ = np.clip(f_ * V_, 0, 1).astype(np.float32); g = simple(f_); y_ = f_.mean(2, keepdims=True); g = g * (1 - tm) + (y_ + (f_ - y_) * .80) * tm; g = g + cv2.GaussianBlur(np.clip(g - .72, 0, 1), (0, 0), 16) * .6; g[:60] = 0; g[-60:] = 0; cv2.imwrite(f"{C}/fin/{f:03d}.png", (np.clip(g, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == "__main__": [frame(f) for f in range(int(sys.argv[1]), int(sys.argv[2]))]
