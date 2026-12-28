"""the near hand at close range: crop, redraw with four fingers, paste back. python3 typing_hand.py NAME.."""
import sys, os, cv2, numpy as np
import gen, prompts as p
from typing_shots import T, HANDS, NO
X0, Y0, WW, HH = 150, 500, 1152, 648; POSE = dict(close="little finger, ring finger and first finger rest on keys, middle finger presses its key", close_b="little finger and ring finger hover one key height up, middle finger rests, first finger presses its key", close_c="little finger stretches down to a key near us, ring finger rests, middle and first finger hover", close_d="little finger reaches forward to a key near us, ring and middle finger rest, first finger hovers")
def draw(n):
    a = cv2.imread(T + n + ".png")[..., :3]; c = T + f"crop_{n}.png"; cv2.imwrite(c, cv2.resize(a[Y0:Y0 + HH, X0:X0 + WW], (2048, 1152), interpolation=cv2.INTER_CUBIC))
    gen.call([c, f"{T}../final/typing.png"], "\n\n".join([p.STYLE, HANDS, "THIS IS AN EDIT OF IMAGE 1, a close view of one right hand on a keyboard, seen from the little finger side. Image 2 shows in its front hand how FOUR fingers look from this side. Everything not listed under CHANGE stays identical in position, size, line, colour and light: wrist, forearm, sleeve, laptop, keys, the other hand at the top.", f"""CHANGE
- The hand shows only three fingers now. Redraw the fingers so that FOUR separate fingers can be counted at a glance, fanned out from near to far: 1 little finger, nearest to us, thinnest and shortest. 2 ring finger. 3 middle finger, longest. 4 first finger, furthest from us, reaching furthest up and to the right. Four knuckles in a row, four fingertips, four nails, with a narrow dark gap between each pair.
- Pose: {POSE[n]}.
- To make room, the four fingers are a little slimmer than the three were. The thumb stays hidden, it is NOT visible.""", NO]), T + f"hand_{n}.png", 0)
def paste(n):
    a = cv2.imread(T + n + ".png")[..., :3].astype(np.float32); h = cv2.resize(cv2.imread(T + f"hand_{n}.png")[..., :3], (WW, HH), interpolation=cv2.INTER_AREA).astype(np.float32); o = a[Y0:Y0 + HH, X0:X0 + WW].copy(); d = cv2.GaussianBlur(np.abs(h - o).max(2), (0, 0), 5); m = (d > 16).astype(np.uint8); m[:, :250] = 0; m[:60] = 0; m[-60:] = 0; m[:, -60:] = 0; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8)); k, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [j for j in range(1, k) if st[j, 4] > 1500]).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((15, 15), np.uint8)).astype(np.float32), (0, 0), 4)[..., None]; a[Y0:Y0 + HH, X0:X0 + WW] = o * (1 - m) + h * m; cv2.imwrite(T + f"f_{n}.png", (a + .5).astype(np.uint8)); print(n, "patch", (m > .5).mean().round(3))
if __name__ == "__main__": [(draw(n), paste(n)) for n in sys.argv[1:]]
