"""scene 6, his spider tee: the same four drawings, only the top changes. python3 s06c.py NAME.."""
import sys
import gen, prompts as p
from s02_morning import MC
from s04_workshop import F as F4
from s06_replied import F
O = F + "../tee/"
SPIDER = """HIS NEW TOP, THE ONLY CHANGE
- The plain black pullover becomes an OVERSIZED SHORT-SLEEVED T-SHIRT with a spider superhero theme, heavy cotton, boxy and loose: dropped shoulder seams, wide sleeves that end just above the elbow and stand away from the arm, soft big folds, round ribbed collar.
- COLOUR BLOCKS like a classic spider hero costume: chest, shoulders and sleeves deep comic red; the side panel under the arm and the lower body very dark navy. One clean curved border between red and navy.
- WEB: thin clean black web lines on all the red. They start at the collar and run outward over shoulder, chest and sleeve, joined by small sagging arcs. The lines follow the folds and the round of the shoulder. Even, hand inked, medium spacing, no mess.
- One bold black spider emblem with eight long thin legs on the middle of the chest, bent with the cloth, partly hidden where the arm or pose hides the chest.
- It is worn cloth, not a tight costume: no mask, no gloves, no muscles printed. Same ink outline weight and same cel shading as the rest of the picture. Red is deep and dark in the night light, never glowing.
- The forearms are bare as before. Where the old sleeve covered the elbow there is now bare skin with the same skin colour, ink line and light."""
KEEP = "THIS IS AN EDIT OF IMAGE 1, a finished film frame. Camera, crop, room, chair, laptop, cans, desk cloth, light, his head, hair, glasses, face, expression, pose, both forearms, both hands and every finger stay identical in position, size, line and colour."
NO = "NEVER DRAW: text, letters, watermarks, a mask, headphones, a phone, a robot, extra arms, extra or missing fingers, new objects, black bars."
def pic(refs, use, extra=""): return refs, "\n\n".join([p.STYLE, KEEP, SPIDER, "USE OF REFERENCES\n" + use] + ([extra] if extra else []) + [NO])
A = "Image 1 is the frame to edit. "
SHOTS = {"typing": pic([F4 + "typing.png", MC], A + "Image 2 is his model sheet, only for his build."),
"notice": pic([F + "notice.png", O + "typing.png"], A + "Image 2 is the same shirt already finished in the shot just before, same camera. Copy that shirt exactly: colours, web spacing, border, emblem, sleeve length."),
"lean": pic([F + "lean.png", O + "typing.png"], A + "Image 2 is the same shirt already finished in the shot before. Copy its colours, web spacing, border, emblem and sleeve length. Here he lies back, so the chest is open and the spider emblem is clearly visible on it, the loose cloth falls softly over chest and stomach."),
"work_low": pic([F + "work_low.png", O + "typing.png"], A + "Image 2 is the same shirt already finished, seen from another height. Copy its colours, web spacing, border and sleeve length. In image 1 he is out of focus in the background: keep exactly that softness, the shirt is just as soft.")}
if __name__ == "__main__":
    import os; os.makedirs(O, exist_ok=True)
    for n in sys.argv[1:]: gen.call(*SHOTS[n], O + n + ".png", 0)
