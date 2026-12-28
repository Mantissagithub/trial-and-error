"""his sleeping hands, redrawn. python3 fix_hands.py NAME..  -> clean/hands/NAME.png (only the hand patch is pasted back)"""
import sys
import gen, prompts as p
from gen import ROOT
from s02_morning import MC, SOFT_ARMS
W = dict(
asleep=(f"{ROOT}/s05_duel/final/asleep.png", """- Redraw only his two forearms and hands on the desk. Right now the near hand is swollen, too big, has no wrist and no thumb, and the far forearm ends like a stump.
- New pose: both arms folded flat on the desk under his cheek, one forearm lying across the other. The black sleeves reach down to the wrists with ribbed cuffs.
- NEAR HAND: comes out of its cuff with a clear narrow wrist, then a relaxed slim hand lying palm down on the cloth. Back of the hand about as long as the fingers. Whole hand from wrist to fingertip no longer than the distance from his eyebrow to his chin. Four slightly bent fingers of natural different lengths, resting close together, AND the thumb clearly visible along the side of the hand nearest to us, lying on the cloth.
- FAR HAND: tucked away under the near sleeve, only the black sleeve of that arm is visible. No bare stump of skin.
- Under his cheek there is only black sleeve."""),
asleep2=(f"{ROOT}/clean/hands/asleep.png", """- NEAR ARM: he wears a long-sleeved black hoodie. Between the elbow and the hand there is now a strip of bare skin with a loose cuff around it like a wristband. Replace this whole strip by ONE continuous black hoodie sleeve with soft folds that runs without a gap to the single ribbed cuff at the wrist. Remove the ribbed cuff at the elbow end.
- FAR ARM: the strip of bare forearm under his chin becomes black hoodie sleeve too. No bare skin between his chin and the near arm.
- THE HAND stays in the same place, same size, palm down, four relaxed fingers. Add the clearly visible thumb: it starts at the wrist on the side nearest to us, lies on the cloth in front of the palm, points to the right, is shorter than the fingers and has a visible nail. A small gap of cloth between thumb and first finger."""),
bed_a2=(f"{ROOT}/clean/hands/bed_a.png", """- Only his hand: keep place, size and the four relaxed fingers. Add the clearly visible thumb: it starts at the wrist on the side nearest to us, lies on the sheet in front of the palm, points to the right, is shorter than the fingers and has a visible nail. A small gap of sheet between thumb and first finger."""),
bed_a=(f"{ROOT}/s06_replied/final/bed_a.png", """- Redraw only his one visible hand lying in front of the pillow. Right now it is too big and has no thumb.
- New hand: a clear narrow wrist coming out of the ribbed black cuff, then a relaxed slim hand lying palm down on the sheet. Whole hand from wrist to fingertip no longer than the distance from his eyebrow to his chin. Four slightly bent fingers of natural different lengths AND the thumb clearly visible along the side of the hand nearest to us, resting on the sheet."""))
if __name__ == "__main__":
    for n in sys.argv[1:]:
        s, c = W[n.split("-")[0]]; gen.call([s, MC], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1. Image 2 is his model sheet. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, crop, face, glasses, hair, hoodie body, pillow or laptop, lamp, mugs, cloth pattern, background, light.", "CHANGE\n" + c, "NEVER DRAW: a missing thumb, two thumbs, a sixth finger, fused fingers, a swollen glove-like hand, a third hand, text, tools, wires, a robot, a changed face."]), f"{ROOT}/clean/hands/{n}.png")
