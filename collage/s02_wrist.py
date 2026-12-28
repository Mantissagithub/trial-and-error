"""his right wrist, natural.  python3 s02_wrist.py feb:a feb:b ..."""
import sys
from concurrent.futures import ThreadPoolExecutor
import gen
O = gen.ROOT + "/s02_reading/"
P = """EDIT OF IMAGE 1
Exactly the same picture, the same framing, every line at the same place: the hair, the head, the glasses, the clothes on the back, the left hand, the paper, the desk cloth, the window and the things on the desk stay completely identical.

ONLY ONE THING CHANGES: the anatomy of his RIGHT wrist and RIGHT forearm at the lower right.
Now the wrist is wrong: it is bent sharply and sticks out to the right like a knob, and the forearm drops straight down.
Draw it right: %s The outer contour from the knuckle of the little finger over the wrist to the elbow is ONE calm, slightly curved line, without a corner, without a bump. The wrist is a little narrower than the back of the hand, then the forearm gets gradually thicker towards the elbow, strong and relaxed, with one or two soft tendon lines. The wrist is straight, in line with the forearm, the hand hangs loose from it.
The FINGERS stay exactly where they are: thumb and index finger pinch the same lower right corner of the top sheet at the same point, same size, same finger shapes. Exactly four fingers and one thumb.
The sleeve is the same garment as in image 1 and sits naturally round the forearm.
Same style: bold black ink outlines, cel shading, fine hatching, the same light and colours. No text."""
V = dict(a="the forearm comes in diagonally from the LOWER RIGHT CORNER of the picture and points up and to the left to the hand, at about 45 degrees.",
         b="the forearm lies on the desk and comes in from the RIGHT and slightly below, at about 30 degrees to the horizontal, the sleeve is cut off by the right and bottom picture edge.")
V["n"] = V["a"] + " THE RIGHT ARM IS COMPLETELY BARE: skin only, all the way to the picture edge. No sleeve, no cuff, no cloth, no band at this arm."
def go(s): n, v = s.split(":"); return gen.call([O + n + ".png"], (P.replace("The sleeve is the same garment as in image 1 and sits naturally round the forearm.\n", "") if v == "n" else P) % V[v], O + f"{n}_wrist_{v}.png")
with ThreadPoolExecutor(6) as p: list(p.map(go, sys.argv[1:]))
