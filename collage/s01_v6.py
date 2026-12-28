"""scene 1 long shot gets his real laptop. one drawing, pasted into the lamp off and lamp on rooms"""
import cv2, numpy as np, shutil, os
from gen import call, ROOT
from s02_morning import LAP, LAPTOP, edit
F = ROOT + "/s01_cold_open/final/"; O = ROOT + "/s01_cold_open/v6_laptop.png"
call([F + "3a_room.png", LAP + "lap_front34.png", LAP + "lap_top.png"], edit("""- Only the laptop on the middle of the desk. Replace the thin laptop with his real one from images 2 and 3, seen straight from the front, standing on the same spot, screen centre in the same place.
- Its screen keeps the same size and the same bright pale cyan glow as before, completely blank. Around it a thicker matte black bezel with cut-off top corners.
- Below the screen two blocky hinges, then the deep black base with the full keyboard and number pad, white-lit key outlines, the large trackpad, and a clearly thick front edge with angled corners.
- The base is slightly wider than the lid because of perspective. The cyan light on the cloth, wall and floor stays the same.""",
    "camera, crop, night light, rain, window, curtain, dark lamp, humidifier, mug, cloth pattern, desk, chair, bed, shelf, whiteboard, monitor, backpack, rug and floor", LAPTOP), O)
a, n = [cv2.imread(q).astype(np.float32) for q in (F + "3a_room.png", O)]
m = np.zeros(a.shape[:2], np.uint8)  # just the laptop, traced, so the lamp light on the cloth stays untouched
for poly in ([(949, 412), (962, 395), (1172, 395), (1184, 412), (1177, 545), (957, 545)], [(957, 532), (1177, 532), (1209, 598), (1207, 611), (1192, 618), (940, 618), (926, 611), (925, 598)]): cv2.fillPoly(m, [np.int32(poly)], 255)
m = cv2.GaussianBlur(m, (5, 5), 0)[..., None] / 255.
for r in ("3a_room", "3b_lamp_on"):
    old = f"{ROOT}/s01_cold_open/{r}_thin_laptop.png"
    if not os.path.exists(old): shutil.copy(F + r + ".png", old)
    cv2.imwrite(F + r + ".png", cv2.imread(old) * (1 - m) + n * m)
