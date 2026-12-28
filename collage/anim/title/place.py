"""blender frames -> scene 1, same grain as the rest. the old title is kept in title/before/"""
import cv2, os, numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for i in range(42):
    f = cv2.imread(f"{A}/title/raw/{i:04d}.png").astype(np.float32)
    f *= 1 - .48 * np.clip((i - 34) / 7, 0, 1) ** 1.5  # the papers fall into the dark of the room
    f += np.random.default_rng(306 + i).normal(0, 3., (1080, 1920, 1)); cv2.imwrite(f"{A}/co/raw/f_{i + 6:03d}.png", f.clip(0, 255).astype(np.uint8))
