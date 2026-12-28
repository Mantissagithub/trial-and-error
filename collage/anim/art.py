# art the 3d test needs: clean plate + flat texture views of roku
import concurrent.futures as cf, sys
sys.path.insert(0, "..")
import prompts as p
from bench_effort import ROKU
from gen import ROOT, call
F, T = f"{ROOT}/s01_cold_open/final", f"{ROOT}/anim/tex"
FLAT = ("OUTPUT\nA flat technical elevation for use as a texture: perfectly straight-on orthographic view, zero perspective, zero tilt, all edges exactly horizontal, vertical or 45 degrees. "
        "Fully transparent background. Even neutral light, no cast shadow, no glow outside the outline, no red or cyan edge offset.\n")
J = [
    ([f"{F}/4a_grip.png"], f"{p.STYLE}\n\nTHIS IS AN EDIT OF IMAGE 1. Keep everything identical in position, size, line and colour: camera, crop, him, his surprised face, both muscular arms, every finger, room, lamp, "
     "laptop, mug, cloth.\n\nCHANGE\n- Remove the small robot completely: no eyes, no fists, no lime glow anywhere. The laptop's slatted side vent is empty, plain dark slats like the rest of the vent, and the "
     f"laptop edge below it is clean and unbroken.\n\n{p.NEVER}", f"{T}/plate_surprised.png", False),
    ([ROKU], f"{p.STYLE}\n\n{p.ROKU}\n\n{FLAT}\nSUBJECT\nONLY the robot's box body seen from the exact front, centred, filling 85 percent of the frame height: chamfered dark warm-grey shell, four corner screws, yellow "
     "diagonal stripes at top left and bottom right, the gold ridged comb with its two posts on top, the round fan with nine bronze blades, the black hub with two round lime eyes. The body is a square, as wide as "
     "it is tall without the comb.\n- NO arms, NO legs, NO shoulder joints. The shell is complete where they would attach.\n- The lime side strip is not visible from the front.", f"{T}/front.png", True),
    ([ROKU], f"{p.STYLE}\n\n{p.ROKU}\n\n{FLAT}\nSUBJECT\nONLY the robot's box body seen from its exact side, the side with the lime light strip, centred, filling 85 percent of the frame height: a tall narrow "
     "rectangle about 0.45 times as wide as it is tall. Left third: dark grey front shell edge. Middle: one tall glowing lime strip in a dark frame. Right part: eight horizontal black heatsink fins with grey gaps.\n"
     "- NO arms, NO legs, NO shoulder joints, NO comb, NO fan sticking out.", f"{T}/side.png", True),
]
with cf.ThreadPoolExecutor(3) as ex: list(ex.map(lambda j: call(*j), J))
