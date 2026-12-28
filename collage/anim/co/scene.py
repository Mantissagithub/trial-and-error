"""cold open, everything except the 3d + c++ shots.  python3 co/scene.py plates|eyes|room|title
frames land in co/raw/<shot>_###.png at 1080p, co/build.sh stitches them"""
import math, os, sys
import cv2, numpy as np
cv2.setNumThreads(3)
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = f"{A}/../s01_cold_open/final"; R = f"{A}/co/raw"; FONT = f"{A}/../../pilot/fonts"
W, H = 1920, 1080
rd = lambda n: cv2.imread(f"{F}/{n}.png", cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
from PIL import Image, ImageDraw, ImageFont

def view(im, z, cx, cy, dx=0, dy=0, flag=cv2.INTER_CUBIC, px=None):
    """zoom about a point of the 2048 art that stays put on screen, output 1080p"""
    k = W / 2048 * z; ox, oy = (cx * W / 2048, cy * H / 1152) if px is None else px
    return cv2.warpAffine(im, np.float32([[k, 0, ox - cx * k + dx], [0, k, oy - cy * k + dy]]), (W, H), flags=flag, borderMode=cv2.BORDER_REPLICATE if im.ndim == 2 or im.shape[2] == 3 else cv2.BORDER_CONSTANT)
def over(bg, fg): a = fg[..., 3:]; return bg * (1 - a) + fg[..., :3] * a
def grade(f, seed, bloom=.5):  # same glow and grain as finish.cpp
    lum = f.max(2, keepdims=True); g = f * ss(.72, 1, lum); b = cv2.resize(cv2.GaussianBlur(cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 8), (W, H)); f = f + b * bloom; f = f / np.maximum(1, f.max(2, keepdims=True))  # keep the hue when it clips, lime must not go yellow
    return f + np.random.default_rng(seed).normal(0, .012, (H, W, 1)).astype(np.float32)
def save(shot, i, f): cv2.imwrite(f"{R}/{shot}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def text(s, size, font="ComicNeue-Bold.ttf", fill=(255, 255, 255), stroke=9):
    f = ImageFont.truetype(f"{FONT}/{font}", size); b = f.getbbox(s, stroke_width=stroke); im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20)); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=(8, 5, 14))
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA).astype(np.float32) / 255

def eyes(n=12):
    shut, half, opened = rd("1a_shut")[..., :3], rd("1b_half")[..., :3], rd("1c_open")[..., :3]
    c, r0, r1 = (998, 570), 330, 822; yy, xx = np.mgrid[0:1152, 0:2048].astype(np.float32); dx, dy = xx - c[0], yy - c[1]; rr = np.hypot(dx, dy); th = np.arctan2(dy, dx); ring = (ss(r0 - 3, r0 + 3, rr) * (1 - ss(r1 - 4, r1 + 2, rr)))[..., None]
    def spin(im, ang, blur):
        acc = np.zeros_like(im); m = 28
        for k in range(m):
            a = th - ang - blur * (k / (m - 1) - .5)
            for turn in range(9):  # blades repeat every 40 deg, borrow the matching blade when the source falls outside the frame
                b = a if turn == 0 else np.where(bad, b + 2 * math.pi / 9, b); sx, sy = c[0] + rr * np.cos(b), c[1] + rr * np.sin(b); bad = (sx < 2) | (sx > 2045) | (sy < 2) | (sy > 1149)
                if not bad[ring[..., 0] > 0].any(): break
            acc += cv2.remap(im, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        return im * (1 - ring) + acc / m * ring
    ang = 0
    for i in range(n):
        im = shut if i < 2 else half if i < 3 else opened; v = 0 if i < 4 else .05 * (i - 3) ** 1.7; ang += v; f = spin(im, ang, min(v * .9, .5)) if v else im
        flare = {3: .35, 4: .22, 5: .1}.get(i, 0); f = f * (1 + flare); j = 5 * max(0, i - 4) / 7; save("a", i, grade(view(f, 1.03 + .10 * (max(0, i - 3) / 8) ** 1.5, 998, 570, j * math.sin(i * 9.1), j * math.cos(i * 7.3)), i, .9 if i >= 3 else .3))

def clock(sec, hour=3.):
    """three o'clock. drawn face, hands added here so the second hand can tick"""
    a = rd("3_clock")[18:1142, 457:1581]; h = a.shape[0]; yy, xx = np.mgrid[0:h, 0:h]; a[np.hypot(xx - h / 2, yy - h / 2) > h / 2 - 10, 3] = 0; f = np.ascontiguousarray(a[..., :3]); c = np.array([h / 2, h / 2])
    for deg, r, tail, w, col in ((hour * 30, 270, 60, 40, (.13, .11, .12)), (hour % 1 * 360, 415, 70, 28, (.13, .11, .12)), (sec * 6, 440, 110, 11, (.16, .14, .72))): d = np.array([math.sin(math.radians(deg)), -math.cos(math.radians(deg))]); cv2.line(f, np.int32(c - d * tail), np.int32(c + d * r), col, w, cv2.LINE_AA)
    cv2.circle(f, np.int32(c), 34, (.13, .11, .12), -1, cv2.LINE_AA); return np.dstack([f, a[..., 3]])
def room(n=26):
    """long shot. the clock on the right wall says three, the rain and the lamp do the rest"""
    off, on, him = rd("3a_room")[..., :3], rd("3b_lamp_on")[..., :3], rd("3_him"); lap = (1065, 590); lampf, vent, ticks, cc, cr = 14, 18, (5, 23), (1806, 212), 57
    glow = np.zeros((1152, 2048, 1), np.float32); g = np.exp(-(((np.mgrid[0:1152, 0:2048][1] - 893) / 44.) ** 2 + ((np.mgrid[0:1152, 0:2048][0] - 600) / 16.) ** 2))[..., None].astype(np.float32)
    sh = np.zeros((1152, 2048), np.float32); cv2.circle(sh, (cc[0] + 7, cc[1] + 9), cr, 1, -1, cv2.LINE_AA); sh = cv2.GaussianBlur(sh, (0, 0), 3)[..., None]; box = (slice(cc[1] - cr, cc[1] + cr), slice(cc[0] - cr, cc[0] + cr))
    # falling rain on the glass, kept behind the grille
    pane = np.zeros((1152, 2048), np.float32); pane[90:468, 803:1230] = pane[90:468, 1254:1690] = 1; bars = cv2.dilate(cv2.morphologyEx((off.max(2) > .50).astype(np.uint8), cv2.MORPH_OPEN, np.ones((4, 4), np.uint8)), np.ones((3, 3), np.uint8)); pane *= 1 - bars; cv2.fillPoly(pane, [np.int32([(800, 358), (868, 358), (898, 456), (856, 470), (768, 470), (768, 452)])], 0); pane[440:, 965:1185] = 0; drops = np.random.default_rng(5).uniform(0, 1, (190, 3))
    for i in range(n):
        wet = np.zeros((1152, 2048), np.uint8)
        for x, y, q in drops: L = int(16 + 26 * q); X, Y = int(803 + 890 * x), int(60 + ((y + i * (.075 + .06 * q)) % 1) * 420); cv2.line(wet, (X, Y), (X - 1, Y + L), int(110 + 110 * q), 2 if q > .92 else 1, cv2.LINE_AA)
        t = i / (n - 1); z = 1.02 + .16 * t * (2 - t); fl = 1 + .10 * math.sin(i * 1.9) + .05 * math.sin(i * 5.3); k = 0 if i < lampf else [.55, .25, .9, 1][min(i - lampf, 3)]
        b = off * (1 - k) + on * k; b = b + (wet / 255. * pane)[..., None].astype(np.float32) * np.float32([.50, .42, .26]); b = b * (1 - .45 * sh); sec = 41 + sum(i >= q for q in ticks) + (.35 if i in ticks else 0)  # the hand overshoots a little on every tick
        c = cv2.resize(clock(sec), (2 * cr, 2 * cr), interpolation=cv2.INTER_AREA); c[..., :3] *= np.float32([.50, .35, .33]) * (1 - k) + np.float32([.53, .45, .47]) * k; b[box] = over(b[box], c)
        teal = np.clip((b[..., 0:1] + b[..., 1:2]) / 2 - b[..., 2:3], 0, 1); b = b * (1 + (fl - 1) * np.clip(teal * 2.2, 0, 1))
        if i >= vent: b = b + g * np.float32([.10, .95, .70]) * {vent: .5, vent + 1: 1, vent + 2: .3}.get(i, .85)      # somebody just woke up in the vent
        f = view(b, z, *lap); f = over(f, view(him, z * (1 + .035 * t), *lap)); save("c", i, grade(f, 200 + i, .55))

def plates():
    """speed line versions of the desk plate, redrawn every other frame. matte = whatever the drawn speed line frame replaced"""
    d, l = rd("4d_smirk")[..., :3], rd("4e_lines")[..., :3]; desk = cv2.imread(f"{A}/tex/plate_surprised.png")[..., :3].astype(np.float32) / 255
    a = cv2.imread(f"{A}/tex/front_cut.png", cv2.IMREAD_UNCHANGED)[..., 3].astype(np.float32) / 255; a[1000:] = 1  # opaque = him, laptop, desk
    solid = (a > .5).astype(np.uint8); n_, lab, st, _ = cv2.connectedComponentsWithStats(1 - solid); a[np.isin(lab, [j for j in range(1, n_) if st[j, 4] < 1500])] = 1; a = (1 - a)[..., None]; cv2.imwrite(f"{A}/co/plates/matte.png", (a * 255).astype(np.uint8)); yy, xx = np.mgrid[0:1152, 0:2048]; dots = (np.sin(xx * math.pi / 5) * np.sin(yy * math.pi / 5) > .55)[..., None]
    for v in range(4):
        rng = np.random.default_rng(40 + v); bg = np.full((1152, 2048, 3), (34, 10, 16), np.uint8); bg = np.where(dots, np.uint8([62, 26, 34]), bg).astype(np.uint8).copy(); c = np.array([900., 470.]); th = 0
        while th < 2 * math.pi:
            w = rng.uniform(.012, .05); r = rng.uniform(330, 640); p = [c + r * np.array([math.cos(th + w / 2), math.sin(th + w / 2)]), c + 2400 * np.array([math.cos(th), math.sin(th)]), c + 2400 * np.array([math.cos(th + w), math.sin(th + w)])]
            left = math.cos(th) < 0; cv2.fillConvexPoly(bg, np.int32(p), (238, 30, 176) if left else (206, 226, 10), cv2.LINE_AA); th += w + rng.uniform(.02, .075)
        cv2.imwrite(f"{A}/co/plates/lines_{v}.png", (np.clip(desk * (1 - a) + bg.astype(np.float32) / 255 * a, 0, 1) * 255).astype(np.uint8))

def title(n=48):
    """drawn punch, white hit, lime burst, title slam, then it breaks and the pieces become paper"""
    def angry(im):  # lids, so he keeps the look the 3d shot ends on
        im = im.copy(); s = 8
        for (x, y), sg in (((994, 369), 1), ((1082, 389), -1)): p = np.array([[-36, -40], [36, -34], [36, -3 + 9 * sg], [-36, -3 - 9 * sg]], float) + [x, y]; o = im[..., :3].copy(); cv2.fillConvexPoly(o, np.int32(p * s), (.085, .07, .075), cv2.LINE_AA, 3); im[..., :3] = o
        return im
    punch, burst = angry(rd("5c_punch")), angry(rd("5d_burst"))[..., :3]; rm = cv2.imread(f"{A}/co/plates/room5.png").astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dots = (np.sin(xx * math.pi / 9) * np.sin(yy * math.pi / 9)); rad = np.hypot((xx - 960) / 960, (yy - 540) / 540)
    base = np.where((dots > 1.05 - .75 * ss(.35, 1.5, rad))[..., None], np.float32([.25, .08, .13]), np.float32([.075, .02, .035])).astype(np.float32)
    my, yr = text("my", 330, stroke=20), text("2026", 640, "Bangers-Regular.ttf", stroke=20); big = np.zeros((yr.shape[0] + 70, my.shape[1] + yr.shape[1] + 10, 4), np.float32); big[:yr.shape[0], -yr.shape[1]:] = yr; my_y = yr.shape[0] - int(my.shape[0] * .80); h, w = big.shape[:2]; big[my_y:my_y + my.shape[0], :my.shape[1]] = np.maximum(big[my_y:my_y + my.shape[0], :my.shape[1]], my); card = np.zeros((h + 60, w + 60, 4), np.float32); off = lambda im, dx, dy, col: over_a(card, im, 30 + dx, 30 + dy, col)
    def over_a(dst, im, x, y, col=None):
        a = im[..., 3:]; c = im[..., :3] if col is None else np.ones_like(im[..., :3]) * np.float32(col); r = dst[y:y + im.shape[0], x:x + im.shape[1]]; r[..., :3] = r[..., :3] * (1 - a) + c * a; r[..., 3:] = r[..., 3:] * (1 - a) + a
    off(big, 18, 18, (.05, .95, .72)); off(big, -7, 0, (.35, .12, .95)); off(big, 7, 0, (.95, .85, .15)); off(big, 0, 0, None)
    card = cv2.resize(card, None, fx=.74, fy=.74, interpolation=cv2.INTER_AREA); full = np.zeros((H, W, 4), np.float32); y0, x0 = 530 - int(yr.shape[0] * .42) - 25, (W - card.shape[1]) // 2; full[y0:y0 + card.shape[0], x0:x0 + card.shape[1]] = card
    # shards: jittered grid of triangles pairs over the lettering
    rng = np.random.default_rng(8); gx, gy = 12, 7; X0, X1, Y0, Y1 = x0 - 20, x0 + card.shape[1] + 20, y0 - 10, y0 + card.shape[0] + 20; P = np.array([[[X0 + (X1 - X0) * i / gx + (rng.uniform(-28, 28) if 0 < i < gx else 0), Y0 + (Y1 - Y0) * j / gy + (rng.uniform(-24, 24) if 0 < j < gy else 0)] for i in range(gx + 1)] for j in range(gy + 1)], np.float32)
    sh = [np.float32([P[j, i], P[j, i + 1], P[j + 1, i + 1], P[j + 1, i]]) for j in range(gy) for i in range(gx)]; V = []
    for q in sh: c = q.mean(0); d = (c - [960, 480]) / 500; V.append((np.array([d[0] * 38 + rng.normal(0, 9), d[1] * 26 - 9 + rng.normal(0, 8)]), rng.uniform(.5, 2.2), rng.uniform(-.22, .22, 3)))
    page = np.full((280, 210, 4), 1, np.float32); page[..., :3] = (.90, .95, .97); [page.__setitem__((slice(y, y + 5), slice(24, 24 + int(rng.integers(100, 165)))), (.55, .5, .5, 1)) for y in range(66, 250, 17)]; page[26:42, 24:150, :3] = .28; page[:4], page[-4:], page[:, :4], page[:, -4:] = [(.05, .03, .05, 1)] * 4
    BREAK = 34
    for i in range(n):
        if i < 2: z = 1.0 + .09 * i; f = grade(over(view(rm, 1.05 + .1 * i, 1024, 560), view(punch, z, 1150, 620)), 300 + i, .4); sm = cv2.GaussianBlur(f, (0, 0), 1); f = sm * .3 + f * .7
        elif i == 2: f = np.zeros((H, W, 3), np.float32)
        elif i in (6, 7): f = np.zeros((H, W, 3), np.float32)
        elif i < 6: k = i - 3; f = grade(np.float32([.62, .66, .66]) * view(burst, 1.10 + .035 * k, 1200, 640, [22, -16, 9, -4][k], [-18, 14, -8, 3][k]), 300 + i, .05)
        else:
            k = i - 8; f = base.copy()
            if i < BREAK: z = [1.35, 1.12, .985, 1.008, 1][min(k, 4)] + .0025 * max(0, k - 4); s = [0, 0, 6, -4, 2, 0][k] if k < 6 else 0; f = over(f, cv2.warpAffine(full, np.float32([[z, 0, 960 * (1 - z) + s], [0, z, 500 * (1 - z) - s * .8]]), (W, H), flags=cv2.INTER_AREA if z < 1 else cv2.INTER_CUBIC)); f = f + (.06 if k == 2 else 0)
            else:
                t = i - BREAK + 1; order = np.argsort([v[1] for v in V])
                for j in order:
                    q, (v, dz, w3) = sh[j], V[j]; c = q.mean(0) + v * t * 1.25 + [0, .75 * t * t]; s = 1 + dz * .055 * t ** 1.35; m = ss(2, 7, t); turn = w3 * t * 1.5; dst0 = (q - q.mean(0)) * (1 - m) + np.float32([[-58, -78], [58, -78], [58, 78], [-58, 78]]) * m
                    a, b_, g_ = turn; pts = np.c_[dst0, np.zeros(4)]; Rx = np.array([[1, 0, 0], [0, math.cos(a * 2), -math.sin(a * 2)], [0, math.sin(a * 2), math.cos(a * 2)]]); Ry = np.array([[math.cos(b_ * 2), 0, math.sin(b_ * 2)], [0, 1, 0], [-math.sin(b_ * 2), 0, math.cos(b_ * 2)]]); Rz = np.array([[math.cos(g_), -math.sin(g_), 0], [math.sin(g_), math.cos(g_), 0], [0, 0, 1]])
                    p3 = pts @ (Rz @ Ry @ Rx).T; pr = p3[:, :2] * s * (900 / (900 - p3[:, 2:]))  + c; pr = np.float32(pr)
                    if pr[:, 0].max() < 0 or pr[:, 0].min() > W or pr[:, 1].max() < 0 or pr[:, 1].min() > H: continue
                    area = abs(cv2.contourArea(pr));
                    if area < 60: continue
                    lit = .72 + .28 * abs(math.cos(a * 2) * math.cos(b_ * 2)); src = np.float32([[0, 0], [209, 0], [209, 279], [0, 279]]); lay = np.zeros((H, W, 4), np.float32)
                    if m < 1:
                        L1 = cv2.warpPerspective(full, cv2.getPerspectiveTransform(q, pr), (W, H)); mk = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(mk, np.int32(pr * 8), 255, cv2.LINE_AA, 3); L1 = L1 * (mk[..., None] / 255.); lay = L1 * np.float32(1 - m)
                    if m > 0: L2 = cv2.warpPerspective(page, cv2.getPerspectiveTransform(src, pr), (W, H), flags=cv2.INTER_AREA); lay = lay + L2 * np.float32(m)
                    al = lay[..., 3:]; f = f * (1 - al) + lay[..., :3] * lit
            f = grade(f, 300 + i, .3)
        save("f", i, f)
if __name__ == "__main__":
    os.makedirs(R, exist_ok=True); [globals()[a]() for a in sys.argv[1:]]
