"""energy drink cans instead of the coffee mugs on the night desk. python3 cans.py NAME.. -> clean/cans/NAME.png, only the patch with the cans is pasted back"""
import sys
import gen, prompts as p
from gen import ROOT
A, B = f"{ROOT}/s04_workshop/final/", f"{ROOT}/s06_replied/final/"
CAN = """THE CANS
- Tall slim half-litre energy drink cans: straight matte BLACK cylinder, narrowed silver neck and silver rim at the top with an open pull tab, narrow silver bottom edge.
- On the front of each can one bold emblem: three parallel ragged vertical claw scratches in bright lime green, like torn by a claw, wider at the top and pointed at the bottom. No letters, no words, nothing else on the can.
- Each can is about 1.7 times as high as the mug it replaces and a little slimmer. Clean ink outline, one vertical highlight, one soft shadow side, small contact shadow on the cloth."""
W = dict(typing=(A, "the three white mugs at the right edge of the desk", "three cans, the front one standing upright where the front mug stood, the second upright just behind it, the third lying on its side behind them, empty"),
         work_low=(B, "the three white mugs at the right", "three cans, standing where the mugs stood, the front one closest to us, the last one lying on its side. Same softness as the mugs had"),
         desk_low=(B, "the one white mug at the far left behind his shoulder", "one can standing in the same place, equally out of focus"))
if __name__ == "__main__":
    for n in sys.argv[1:]: d, old, new = W[n]; gen.call([d + n + ".png"], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line, colour and light: camera, crop, the man, face, hands, laptop, chair, room, lamp, cloth and its pattern.", CAN, f"CHANGE\n- Remove {old}. In their place: {new}.\n- No mug, no cup, no coffee anywhere.", "NEVER DRAW: letters, words, numbers, a mug, a robot, tools, wires, a changed hand, a changed face."]), f"{ROOT}/clean/cans/{n}.png")
