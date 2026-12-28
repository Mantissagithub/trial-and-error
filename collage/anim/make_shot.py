"""timing sheet: 24 fps, 60 frames. roku on 2s, camera/dust/eyes on 1s"""
import math, os
F, N = "../s01_cold_open/final", 60
pos = {0: (1138, 1000), 2: (1000, 960), 4: (880, 900), 6: (812, 735), 8: (770, 688), 10: (735, 725), 11: (712, 800), 12: (692, 895), 14: (690, 912), 17: (690, 900), 19: (690, 850), 22: (677, 730), 25: (675, 790), 28: (675, 770), 47: (675, 782), 50: (675, 766), 99: (675, 770)}
def lerp(t, f):
    k = sorted(t); a = max(x for x in k if x <= f); b = min([x for x in k if x >= f] or [k[-1]]); u = 0 if a == b else (f - a) / (b - a); return [p + (q - p) * u for p, q in zip(t[a], t[b])]
# his reaction: which drawing, from which frame. eyes lead roku by a frame, reflexes lag him by one
faces = [(0, "face_half"), (2, "face_blank"), (6, "face_wow"), (10, "face_blank"), (13, "face_flinch"), (16, "face_half"), (17, "face_blank"), (28, "face_half"), (38, "smirk")]
morph = {36: .72, 37: .88}                                             # half -> smirk, bent not faded
head = {0: (0, 0), 5: (0, 0), 8: (1, -6), 11: (0, -3), 12: (0, 0), 13: (-1, 9), 15: (-1, 6), 18: (-2, 3), 22: (-1, -1), 28: (0, 0), 35: (0, 0), 38: (-2, 6), 41: (-1, 1), 99: (-1, 1)}
os.makedirs("frames/out", exist_ok=True); rows = []
for f in range(N):
    q = f // 2 * 2; s = f - 12
    sy = {0: 16, 1: -11, 2: 8, 3: -5, 4: 3, 5: -1}.get(s, 0); sx = {0: -5, 1: 4, 2: -3, 3: 1}.get(s, 0); z = 1.012 + .030 * f / N + {0: .022, 1: .014, 2: .007}.get(s, 0)
    x, y = lerp(pos, q)
    if f < 4: row = [f"{F}/{'4a_grip' if f < 2 else '4b_climb'}.png", "-", 0, 0, 0, 0]
    else: row = ["tex/plate_surprised.png", f"frames/roku/{q:03d}.png", x, y, 1, 1 if f >= 12 else .35 if f >= 10 else .12]
    tx, ty = lerp(pos, min(f + 1, 59)); dx, dy = tx - 990, ty - 150 - 360                 # look at his face, not his belly
    ix, iy = max(-21, min(21, dx / 16)), max(1, min(11, dy / 45))
    face = [n for k, n in faces if k <= f][-1]; hx, hy = lerp(head, f); t = f - 13; st = 9 * math.exp(-t / 7) * math.sin(t * .95 + .4) if t >= 0 else (-3 * math.sin((f - 6) / 6 * math.pi) if 6 <= f < 12 else 0)
    rows.append(" ".join(map(str, [*row[:2], f"frames/out/{f:03d}.png", *row[2:], z, sx, sy, (s + 1) / 5 if 0 <= s < 4 else 0, s if s >= 0 else -1, round(min(1, .55 + .45 * max(0, f - 4) / 8), 2),
                                    1 if 12 <= f < 20 else 0, face, "smirk", morph.get(f, 0), round(ix, 1), round(iy, 1), hx, hy, round(st, 2)])))
open("shot.txt", "w").write("\n".join(rows) + "\n")
