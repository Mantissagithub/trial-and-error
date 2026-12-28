"""july, the seventh master: the mirror in the dojo. python3 s065_mirror.py NAME.."""
import os, sys
import gen, prompts as p
O = gen.ROOT + "/s065_mirror/"; F3 = gen.ROOT + "/s03_masters/final/"; os.makedirs(O, exist_ok=True)
NO = "NEVER DRAW: a person, a robot, a reflection, a face, text, letters, numbers, symbols, a floor, a wall, a cast shadow, a glow, sparkles, dragons or carvings, cracks, a second mirror, curtains."
LOOK = "MATERIAL AND LIGHT: plain thick dark brown wood with a little grain, square simple joints, the same wood as the posts in image 1. Warm orange lantern light from above on the top edges, cool dark indigo shadow on the lower half. Quiet colours."
GLASS = "THE GLASS: one single completely flat, even, very dark blue black colour, no gradient, no shine, no lines. A film picture is placed there later."
SHOTS = {
"one": ([F3 + "dojo.png"], "\n\n".join([p.STYLE, "ONE CUT-OUT ON A FULLY TRANSPARENT BACKGROUND, nothing else in the picture.\nA tall old standing mirror from a training hall, seen exactly from the front, perfectly upright and symmetrical, no perspective. One upright rectangular frame, 38 percent of the picture width and 90 percent of the picture height, from 5 to 95 percent of the height, centred. The frame bars are 2.5 percent of the picture width thick. It stands on two short heavy wooden feet at its lower corners.", GLASS, LOOK, "USE OF REFERENCES\nImage 1: wood, line and light only.", NO])),
"three": ([F3 + "dojo.png", O + "one.png"], "\n\n".join([p.STYLE, "ONE CUT-OUT ON A FULLY TRANSPARENT BACKGROUND, nothing else in the picture.\nThe mirror of image 2 with two side wings folded open: THREE upright rectangular mirror panels of exactly the same size next to each other, joined by small dark metal hinges, all seen flat from the front, no perspective, no gaps. The whole thing goes from 4 to 96 percent of the width and from 6 to 94 percent of the height. Each panel has its own wooden frame bar of 1.8 percent of the picture width. All three stand on short heavy wooden feet on one line.", GLASS.replace("THE GLASS:", "THE GLASS of all three panels:"), LOOK, "USE OF REFERENCES\nImage 1: light only. Image 2: the exact same wood, frame and feet.", NO]))}
if __name__ == "__main__":
    for n in sys.argv[1:]: gen.call(*SHOTS[n], O + n + ".png", True)
