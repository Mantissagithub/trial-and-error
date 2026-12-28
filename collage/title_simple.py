"""the title card again, simple: one idea, three tones, lime in one place. python3 title_simple.py NAME.."""
import sys
import gen, prompts as p
from s02_morning import MC, F1
O = f"{gen.ROOT}/title_gen/"
LOOK = """THE LOOK
- One quiet, confident still from a high-end Japanese anime film, designed by a graphic designer who removes things. The tension of Blue Lock (a cold dark room, hunger, a person who has just understood why he lost) is carried by black space and one look, NOT by effects.
- Flat hand-drawn 2D cel drawing: clean confident ink lines, few of them, one hard shadow shape per surface, large calm areas of solid black. Slight natural unevenness of a human hand in the line.
- Exactly these colours: near-black #0A0A10, one dark blue-grey, bone white #EFEBE2, his natural skin tone in shadow. Electric lime #B9F91A appears in ONE single place, named below, and nowhere else."""
TYPE = """THE LETTERING
- Reads exactly TRIAL AND ERROR, English capitals, once, spelled T-R-I-A-L, A-N-D, E-R-R-O-R.
- Flat bone white shapes. Heavy, condensed, slightly forward-leaning, straight cuts, even thickness, tight even spacing, like the logo of a serious sports film. Drawn by hand but plain.
- NO outline, NO bevel, NO 3D side, NO shadow, NO glow, NO texture, NO scratches, NO spikes, NO second colour."""
NO = "NEVER DRAW: flames, aura, smoke, lightning, cracks in the background, glass splinters, particles, sparks, speed lines, lens flares, glowing outlines, red or cyan edges, halftone dots, gradients, texture overlays, extra text, Japanese characters, signature, watermark, logo, football, uniform, a second person, extra fingers, black bars, border."
def pic(refs, use, *b): return refs, "\n\n".join([LOOK, TYPE, *b, "USE OF REFERENCES\n" + use, "FRAME\n- 16:9. All lettering inside the middle 84 percent of the width and between 14 and 86 percent of the height.", NO])
SHOTS = {
"ego_simple": pic([MC, F1 + "4d_smirk.png"], "- Image 1 is his model sheet: copy face, hair, glasses and moustache exactly. Image 2 shows him in the finished film: match how the face is drawn. Ignore the coloured edges, the dots, the room and the pose in both.", p.HIM, """PICTURE
- His face, frontal, very close, on the RIGHT half of the frame, coming out of solid black. Only the side of the face nearest to the right edge is lit, by one cold hard light. The other half is the same black as the background, no line around it.
- Chin slightly down, he looks straight at us through his glasses. Calm, no smile, no frown lines. Both eyes visible.
- THE LIME: only the iris of his lit eye. A flat lime ring, no glow, no trail.
- The LEFT half is empty black and holds the lettering in three left-aligned lines, TRIAL / AND / ERROR, AND much smaller, together about 44 percent of the frame width and half the height. It does not touch the face."""),
"wall_simple": pic([MC], "- Image 1 is his model sheet: use the view from behind for hair, hoodie, trousers, shoes. Ignore the coloured edges and dots.", p.HIM, """PICTURE
- A completely black frame. The lettering is enormous and frontal, two lines, TRIAL AND above, ERROR below and bigger, about 80 percent of the frame width, in the upper two thirds.
- He stands small below it, exactly in the middle, seen from behind, full body, hands in his pockets, head raised to the word. 24 percent of the frame height. Drawn almost only as a dark blue-grey silhouette with three or four white light edges on hair, shoulders and shoes. A narrow plain pool of pale light under his feet, nothing else on the floor.
- He does not touch or cover any letter, there is clear black space between his head and ERROR.
- THE LIME: only the letter O in ERROR is flat lime instead of white."""),
"logo_simple": pic([F1 + "5c_punch.png"], "- Image 1 shows ROKU, a small robot from this film: take ONLY the two plain round lime eyes on a black round hub. Do not draw the robot.", """PICTURE
- Only the lettering on plain near-black, centred, a lot of empty space around it. Two lines: TRIAL AND smaller above, ERROR very big below, both the same width, about 66 percent of the frame width.
- ONE gesture: a single perfectly straight thin diagonal cut goes through ERROR from lower left to upper right. The upper part of the word is shifted a tiny bit to the right along the cut. The gap shows only the black background. Clean like a blade through paper.
- THE LIME: inside the O of ERROR, whose inner space is black, sit two small plain round flat lime dots side by side, the eyes of ROKU looking out. No glow.""")}
if __name__ == "__main__":
    for n in sys.argv[1:]: r, t = SHOTS[n]; gen.call(r, t, O + n + ".png", 0)
