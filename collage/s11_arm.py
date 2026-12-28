"""the laugh at 6:24 again, only the raised arm.  python3 s11_arm.py"""
from concurrent.futures import ThreadPoolExecutor
import gen
O = gen.ROOT + "/s11_titan/"
KEEP = """EDIT OF IMAGE 1, a finished anime picture. Keep everything exactly as it is, in the same place and the same size: the face, the laughing mouth, the glasses, the moustache, the hair, the lamp, the laptop, the desk, the sweater, the arm lying on the desk, the thick black ink lines, the flat cel colours, the warm lamp light, the thin blue rim light, the black background. CHANGE ONLY HIS RAISED ARM (the one at the right side of the body, whose hand is at his head), because its anatomy is wrong: the thumb is missing, the forearm is too long and too thick, and the elbow is lost in a baggy sleeve.
"""
BODY = """
ANATOMY: it is his LEFT arm. Upper arm comes down from the shoulder, one clear bony elbow, one forearm, a narrow wrist, one hand. The forearm is as long as the upper arm, lean, widest just above the elbow and clearly narrower at the wrist, the same thickness as the forearm that lies on the desk. The back of the hand and the knuckles face the viewer. Exactly four fingers and one thumb, natural lengths, the middle finger longest. The sleeve is the same olive ribbed knit, pushed up neatly and tight around the arm just above the elbow, no hanging bag of cloth. The bare elbow rests on the desk and casts a small shadow. The whole arm stays left of the laptop and does not touch it. No text."""
V = dict(
 a="THE NEW ARM: elbow on the desk, the forearm goes up to the head at a slight lean, the palm lies on his forehead, the four fingers together point to the upper left and their tips go into the front of the hair, the thumb points down along his temple beside the glasses and is clearly visible. The eye on that side stays visible.",
 b="THE NEW ARM: elbow on the desk, the forearm goes up beside the face, and he leans the side of his head into the hand while he laughs: the palm at his temple, the four fingers slightly spread run up into the hair above the forehead, the thumb rests on the cheekbone just below the glasses and is clearly visible. The whole face, both lenses and the whole mouth stay free.")
with ThreadPoolExecutor(2) as ex: print(list(ex.map(lambda k: gen.call([O + "laugh.png"], KEEP + V[k] + BODY, O + f"laugh_arm_{k}.png"), V)))
