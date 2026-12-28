"""his viewer turns out to be the window on his own github card.  python3 fix2/jcard.py  (RG=from:to)  -> fix2/raw/jcard_###.png
0..71 are new, 72..85 take the place of the last fourteen frames of shot l in scene 9"""
import fix as F
from fix import *
M = B.load("s9"); NEW, ALL = 72, 86; ez9, HB9 = M.ez, M.hallbg_
def grade(o): o = np.clip(o * M.VIG, 0, 1).astype(np.float32); return post.blush(o, simple(o)) * post.V
OG = cv2.imread(CF + "pages/jcat_og.png")[..., :3].astype(np.float32) / 255; WIN = (580, 120, 1220, 520)  # where the window sits on the card
URL = "github.com/Mantissagithub/jcat"; CX, CY, CW = 1200, 398, 1190
def tag():
    w = int(M.TYPE(60).getlength(URL)) + 72; im = Image.new("RGBA", (w, 104), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, 103), 10, (9, 8, 11, 255)); d.rounded_rectangle((7, 7, w - 8, 96), 6, (196, 178, 140, 255)); d.text((w / 2, 56), URL, font=M.TYPE(60), fill=(20, 17, 22, 255), anchor="mm"); return tex(im)
def main():
    LN = cv2.imread(M.P9 + "lantern.png", -1).astype(np.float32) / 255; LN[..., :3] *= LN[..., 3:]; y_, x_ = np.nonzero(LN[..., 3] > .5); LN = LN[y_.min():y_.max() + 1, x_.min():x_.max() + 1]; lx0 = 1016 - x_.min()
    fr = M.JC(cv2.imread(M.P9 + "jcat/v_083.png").astype(np.float32) / 255); fr = np.ascontiguousarray(fr[:int(fr.shape[0] * .60), :int(fr.shape[1] * .86)]); cv2.rectangle(fr, (0, 0), (fr.shape[1] - 1, fr.shape[0] - 1), (.03, .03, .04), 7)
    WX, WY, w0 = 1212, 470, 1200; h0 = w0 * fr.shape[0] / fr.shape[1]; s1 = CW / 1280.; one = np.ones((H, W, 1), np.float32); TG = tag(); og = np.clip((OG - .02) * .96 + .05, 0, 1); og[:3] = og[-3:] = og[:, :3] = og[:, -3:] = (.36, .37, .38)
    a0 = np.float32([WX - w0 / 2, WY - h0 / 2, w0, h0]); a1 = np.float32([CX - CW / 2 + WIN[0] * s1, CY - 320 * s1 + WIN[1] * s1, 640 * s1, 400 * s1])
    for t in range(*map(int, os.environ.get("RG", f"0:{ALL}").split(":"))):
        i = 88 + t; fk = M.flick(i); u = ez9((t - 2) / 27.); r = a0 * (1 - u) + a1 * u; run = t >= NEW; j = t - NEW; k = mix(.66, .50, u); RY = 1010; x = mix(455, 335, u) + (11 * j + .7 * j * j if run else 0)
        g = int(np.interp(t, [0, 3, 24, 40, 56, 72], [83, 83, 40, 30, 40, 32])) if not run else j % 12; a = "lamprun" if run else "holder"; b = M.body(a, g, x, RY, k, False, L0=(.40, .44, .50), L1=(1.12, .92, .66)[::-1], warm=-1); h1, h2 = M.at(a, g, "l", x, RY, k, False), M.at(a, g, "r", x, RY, k, False); q_ = k / .66; cx, cy = (h1[0] + h2[0]) / 2 + 34 * q_, (h1[1] + h2[1]) / 2 + 26 * q_; LX, LY = cx - 26 * q_, cy + 160 * q_
        d = np.hypot(xx - LX, (yy - LY) * 1.05); lit = np.clip(1.15 - d / 2100, 0, 1)[..., None] ** .8; far = np.clip(1.30 - d / 1700, .3, 1)[..., None]; f = .01 + HB9() * lit
        gone = t < 17
        if gone > 0: q = M.lay(np.zeros((H, W, 3), np.float32), np.dstack([cv2.resize(fr, (max(2, int(fr.shape[1])), max(2, int(fr.shape[1] * r[3] / r[2])))), np.ones((int(fr.shape[1] * r[3] / r[2]), fr.shape[1]), np.float32)]).astype(np.float32), r[0] + r[2] / 2, r[1] + r[3] / 2, r[2], lit=1.); m = (q.sum(2, keepdims=True) > 0); f = f * (1 - m) + q * (.40 + .66 * far) * fk * m; sg = 1 - ss(1, 6, t); f = f * (1 - sg) + M.sign(f.copy(), r[0] + r[2] / 2, r[1] - 58) * sg
        top = np.zeros((H, W, 1), np.float32); f = M.shade(f, x, RY, k); f = D.over(f, b); L_ = D.warp(LN, .25 * q_, lx0 + 260, 14, cx - 26 * q_, cy - 24 * q_, .05 * math.sin(i * .5) * (1 + run)); f = D.over(f, L_ * np.float32([fk, fk, fk, 1])); f = D.over(f, b * np.max([np.clip((36 * q_ - np.hypot(xx - p[0], yy - p[1])) / 3, 0, 1) for p in (h1, h2)], 0)[..., None]); top = np.maximum(b[..., 3:], L_[..., 3:])
        glow = np.exp(-(d / (230 * q_)) ** 2)[..., None] * np.float32([.03, .09, .16]) * fk; f = M.cam((f + glow).astype(np.float32), 1.04, 960, 560); f = grade(M.dust(f, i, 0, 1900, 100, 900, .6))
        # the card is always exactly around the window, so pulling back is enough to show it
        sx, sy = r[2] / 640., r[3] / 400.; Mx = np.float32([[sx, 0, r[0] - WIN[0] * sx], [0, sy, r[1] - WIN[1] * sy]]); c = cv2.warpAffine(np.dstack([og, np.ones(og.shape[:2], np.float32)]), Mx, (W, H), flags=cv2.INTER_AREA if sx < 1 else cv2.INTER_LINEAR); al = np.full(og.shape[:2], ss(6, 16, t), np.float32); al[WIN[1]:WIN[3], WIN[0]:WIN[2]] = ss(11, 14, t); m = cv2.warpAffine(al, Mx, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        warm = np.clip(1.22 - d / 2300, .45, 1.)[..., None] * fk * np.float32([.80, .90, .97]); c3 = c[..., :3] * warm; sh = cv2.GaussianBlur(m, (0, 0), 26)[..., None]
        if t >= 32: v = t - 32; y = CY + 320 * s1 + 66 - 16 * math.exp(-v / 2.2) * math.cos(v * .9); e = np.zeros((H, W, 3), np.float32); z = M.lay(e, TG, CX, y, 800, lit=1.); tm = (M.lay(e, np.dstack([np.ones_like(TG[..., :3]) * TG[..., 3:], TG[..., 3:]]).astype(np.float32), CX, y, 800, lit=1.).max(2, keepdims=True) > .5) * ss(-1, 3, v); c3 = c3 * (1 - tm) + z * warm * tm; m = np.maximum(m, tm)
        P = M.cam(np.dstack([c3, m]).astype(np.float32)[..., :3], 1.04, 960, 560), M.cam(np.repeat(m, 3, 2).astype(np.float32), 1.04, 960, 560)[..., :1], M.cam(np.repeat(top, 3, 2).astype(np.float32), 1.04, 960, 560)[..., :1], M.cam(np.repeat(sh, 3, 2).astype(np.float32), 1.04, 960, 560)[..., :1]
        free = 1 - np.clip(P[2], 0, 1); f = f * (1 - .45 * P[3] * free * (1 - P[1])); f = f * (1 - P[1] * free) + P[0] * post.V * P[1] * free; save("jcard", t, f)
if __name__ == "__main__": main()
