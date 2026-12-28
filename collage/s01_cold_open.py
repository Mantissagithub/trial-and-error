#!/usr/bin/env python3
"""section 1 stills. each panel = one base drawing, every other pose is an edit of that base.

usage: python3 s01_cold_open.py p1 p2 ...   # existing files are skipped, delete one to redraw it
"""
import concurrent.futures as cf, sys
from bench_effort import V, MC, ROKU, STYLE, HIM, BOT
from gen import ROOT, call

O, M = f"{ROOT}/s01_cold_open", f"{ROOT}/bg_mockups"
LSIDE = f"{V}/set/laptop_views/lap_side.png"
KEEP = ("Edit the FIRST image, an anime film frame. Keep the camera, framing, background, lighting, line work and everything not mentioned "
        "exactly identical, pixel for pixel where possible. Change only this: ")
# panel: (base refs, base prompt, {pose: (extra refs, edit, cutout)})
P = {
    "p1": ([ROKU], f"{STYLE} {BOT} Extreme close-up straight on: only the robot's round fan fills the whole frame, its curved blades edge to edge, "
                   "the black hub in the exact centre with two big round lime eyes wide open, blazing at the viewer. Lime light catches the blade "
                   "edges, everything else falls to near black, fine halftone at the edge of the glow.",
           {"half": ([], "the two lime eyes are half open, like horizontal half circles with the top half closed by a dark eyelid, and glow about half as bright, "
                         "so the blades are much dimmer.", False),
            "shut": ([], "the eyes are fully off: two barely visible dark circles on the hub, no lime light anywhere. The fan blades are only just "
                         "visible as very dark indigo shapes.", False)}),
    "p2": ([f"{M}/10_extreme_long_A_room.png"], KEEP + "remove all falling rain streaks from the air, and remove the foreground rooftop, water tanks, pipes and "
           "parapet along the bottom of the frame, continuing the buildings, trees and wet street down naturally. Keep the lit window, the man in it, "
           "puddles, clouds and moon.",
           {"front": ([f"{M}/10_extreme_long_A_room.png"], None, True)}),
    "p3": ([f"{M}/06_long_shot_A_room.png"], KEEP + "remove the young man and the black chair completely. Show the desk cloth, floor and the whole glowing "
           "laptop that were hidden behind him.",
           {"him": ([f"{M}/06_long_shot_A_room.png"], None, True)}),
    "p4": ([f"{M}/05_low_angle_A_room.png", ROKU, MC], KEEP + "the small robot now stands with its body tilted back so its fan face and lime eyes look up at the "
           f"young man, fists on its hips. The young man looks down at it with a small one-sided smirk. {BOT} {HIM}",
           {"a_grip": ([ROKU, LSIDE], "the robot is no longer standing on the desk. It is still inside the laptop's slatted side vent: only its two yellow-striped "
                       "fists grip the vent's lower edge and its two lime eyes glow in the dark between the slats. The young man's face is neutral, surprised, "
                       "eyebrows slightly raised.", False),
            "b_climb": ([ROKU, LSIDE], "the robot is halfway out of the laptop's side vent: body squeezed through the slats, one leg over the edge, one arm pushing "
                        "down on the desk cloth. The young man's face is neutral, surprised, eyebrows slightly raised.", False),
            "c_land": ([ROKU], "the robot has just landed on the desk cloth beside the vent in a low crouch, knees bent, one fist on the cloth, two small dust puffs. "
                       "The young man's face is neutral, surprised, eyebrows slightly raised.", False),
            "e_lines": ([], "replace the room behind them, meaning the window, curtain, wall and lamp, with converging manga speed lines in purple and teal, halftone in the "
                        "darker areas. The desk cloth, laptop, mug, robot and young man stay.", False)}),
    "p5": ([f"{M}/09_action_A_room.png", ROKU], KEEP + f"the big fist is even larger and closer to the camera, filling the lower right, and clearly shows four fingers curled "
           f"in a fist plus the thumb. {BOT}",
           {"a_windup": ([ROKU], "one moment earlier: the robot is smaller and further away in mid-air above the desk, body twisted, the punching fist pulled far back "
                         "behind its body, the other arm forward for balance.", False),
            "c_burst": ([], "replace the entire room with an explosive white and lime impact burst and thick black radial action lines.", False)}),
}
CUT = {"p2": "From this image keep ONLY the foreground rooftop along the bottom of the frame: the parapet, water tanks, pipes and nearest leaves, in exactly the same position "
             "and size. Everything else is fully transparent. No rain streaks.",
       "p3": "From this image keep ONLY the young man seen from behind and the black chair he sits on, in exactly the same position and size, with the teal rim light. "
             "Everything else is fully transparent: no desk, laptop, floor or glow."}


def panel(p):
    refs, prompt, poses = P[p]
    base = f"{O}/{p}_base.png"
    with cf.ThreadPoolExecutor(5) as ex:
        cuts = [ex.submit(call, r, CUT[p], f"{O}/{p}_{n}.png", True) for n, (r, e, c) in poses.items() if c]
        if call(refs, prompt, base):
            cuts += [ex.submit(call, [base] + r, KEEP + e, f"{O}/{p}_{n}.png") for n, (r, e, c) in poses.items() if not c]
        for c in cuts: c.result()


if __name__ == "__main__":
    for p in sys.argv[1:] or P: panel(p)
