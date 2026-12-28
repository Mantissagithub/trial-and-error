"""the hand at 6:24 again.  python3 s11_hand.py"""
from concurrent.futures import ThreadPoolExecutor
import gen
O = gen.ROOT + "/s11_titan/"
A = """EDIT OF IMAGE 1, a finished anime picture. Keep everything exactly as it is, in the same place and the same size: the face, the laughing mouth, the glasses, the moustache, the hair, the strong raised forearm and its elbow on the desk, the sweater, the other arm, the lamp, the laptop, the desk, the ink lines, the flat cel colours, the light, the black background.
CHANGE ONLY THE HAND AT THE END OF THE RAISED ARM, his LEFT hand. Now it is too small and the fingers are short and claw-like. Draw it like a master of anime hands would: a man's hand in the right size (from the wrist to the middle fingertip as long as his face from chin to hairline), solid palm, relaxed natural fingers, calm confident outlines, few lines inside, clean knuckles, short nails.
"""
B = "\nThe wrist continues the forearm without a kink. Exactly one hand with four fingers and one thumb, no extra or missing fingers, no claw, no spikes. The laughing mouth, the nose and both eyes stay visible. No text."
V = dict(
 e="THE POSE: he rests the side of his head on the open hand. The heel of the hand is at the jaw, the palm lies flat on the cheek and temple, seen from its back edge. The four long fingers lie close together side by side, gently curved, and slide up into the hair above the temple, their tips disappear completely under the curls. The thumb is hidden behind the jaw line, only its base shows.",
 f="THE POSE: he leans his cheek on a LOOSE RELAXED FIST. The four fingers are folded softly into the palm, seen from the back of the hand and the knuckles: four rounded knuckles in a gentle arc, the folded fingers side by side against the cheekbone, the thumb folded easily over the index finger. The fist touches the cheek and temple beside the glasses.",
 g="THE POSE: he laughs and runs the hand back through his hair. The palm is at the temple, the back of the hand faces the viewer, four long fingers in a relaxed even fan go up and back through the curls, hair falls between them and covers the fingertips. The thumb rests lightly in front of the ear side of the temple, straight and natural.")
with ThreadPoolExecutor(3) as ex: print(list(ex.map(lambda k: gen.call([O + "laugh_arm_c.png"], A + V[k] + B, O + f"laugh_hand_{k}.png"), V)))
