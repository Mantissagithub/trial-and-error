"""scene 4, the typing, done properly. one close shot of both hands and a few poses for it, plus poses for the wide shot. python3 typing.py NAME.."""
import sys
import gen, prompts as p
from gen import ROOT
from s02_morning import LAP, MC, LAPTOP
from s04_workshop import F as F4
from s06_replied import DETAIL, CINE
T = f"{ROOT}/s04_workshop/typing/"; HANDS = """THE HANDS
- Correct anatomy above everything else: each hand has exactly four fingers and one thumb, three visible segments per finger with short crease lines at the joints, short natural nails, fingers of different length, slim tendons on the back of the hand, a real wrist, bare toned forearm, black sleeves pushed up to the elbow.
- Relaxed fast typing posture of somebody who types all day: wrists low and quiet, palms hovering just above the palm rest, fingers softly curved like holding a small ball, every fingertip belongs to one key."""
NO = "NEVER DRAW: readable letters or numbers on the keys, text, logos, tools, wires, a missing or extra finger, a detached fingertip, a smeared or blurred finger, motion lines, a third hand, rings, a watch, a robot."
def step(src, c): return [T + src + ".png" if "/" not in src else src], "\n\n".join([p.STYLE, HANDS, "THIS IS AN EDIT OF IMAGE 1, the next key frame of the same typing animation. Everything not listed under CHANGE stays identical in position, size, line, colour and light: camera, laptop, every key, both forearms, wrists, palms, sleeves, background.", "CHANGE, ONLY THE FINGERS\n" + c, NO])
W = "- Only the front hand on the left of the laptop screen. "
SHOTS = {
"close": ([T + "rejected/close_2.png", F4 + "typing.png"], "\n\n".join([p.STYLE, HANDS, "THIS IS AN EDIT OF IMAGE 1. Image 2 only shows how four fingers of such a hand look from this side. Everything not listed under CHANGE stays identical in position, size, line, colour and light: camera, laptop body, ports, vents, screen glow, sleeves, both forearms, the whole far hand, the palm of the near hand, room.", """CHANGE
- NEAR HAND: it shows only three fingertips. It must show FOUR: add the first finger as the furthest one, behind the middle finger, reaching a little further to the right and up, softly curved, its fingertip with nail on a key between the middle finger and the thumb of the far hand. In order from us: little finger, ring finger, middle finger, first finger. Still no thumb on this hand.
- The trackpad outline in front of the keys at the bottom is removed, that strip is plain smooth dark laptop surface.
- The one very long key along the lower edge of the key field is split into four normal keys of the same size as their neighbours, following the same grid.""", NO])),
"close_b": step("close", "- Near hand (still no thumb visible): little finger and ring finger lift about one key height, first finger presses down. Far hand: middle finger presses down."),
"close_c": step("close", "- Near hand (still no thumb visible): ring finger presses down, first and middle finger lift about one key height. Far hand: first finger lifts, thumb taps the space bar."),
"close_d": step("close", "- Near hand (still no thumb visible): little finger stretches a little to the side and presses a key, the other three hover with a natural curve. Far hand: ring finger presses down, first finger lifts slightly."),
"wide_b": step(F4 + "typing.png", W + "The first finger, nearest to us, is lifted about one key height, softly curved, the middle finger presses its key. The other fingers rest on their keys."),
"wide_c": step(F4 + "typing.png", W + "The first finger presses its key a little further forward, middle finger and ring finger are lifted about one key height with a natural curve."),
}
if __name__ == "__main__":
    for n in sys.argv[1:]: r, t = SHOTS[n]; gen.call(r, t, T + n + ".png", 0)
