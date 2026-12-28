"""scene 6, last beat: he gets up. a little belly now, the arms are still there. python3 s06d.py look | flex"""
import sys
import gen, prompts as p
from s02_morning import MC
from s06_replied import F
T = F + "../tee/final/"; O = F + "../belly/"
BUILD = """HIS BUILD NOW (the point of this picture)
- Same man, same face, a few kilos heavier after months in a chair. A strong man who got a little soft, never a fat caricature and never a six pack.
- BELLY: one soft, round, modest belly. The shirt lies on it, so its outline is a clear smooth outward curve from under the chest to the waistband, sticking out roughly a hand's width further than the chest. The cloth is stretched smooth over the roundest point and falls in two or three small folds under it.
- STILL STRONG: very broad shoulders, thick neck, big chest, round heavy shoulder muscle under the sleeve, thick upper arms that fill the sleeve, strong forearms with one clear muscle line.
- FACE: the same jaw, cheeks a touch fuller, one tiny soft fold under the chin because he looks down."""
SHIRT = """SHIRT: exactly the shirt in image 1. Deep comic red chest, shoulders and short wide sleeves with thin even black web lines, very dark navy side panels and lower body, one curved border, one black eight legged spider on the middle of the chest, bent with the body. The hem covers the waistband completely, no bare skin at the belly. Plain dark grey sweatpants."""
ROOM = """ROOM AND LIGHT: exactly the room of image 1 at night. Dark panelled wall, the closed door far left, window light bars falling on the wall at upper right, the same patterned dark desk cloth. Cool laptop light from the right on his front, thin warm lamp rim on his back. Everything but his shirt is near grey and very dark."""
NO = "NEVER DRAW: text, letters, watermarks, headphones, a mug, a robot, a phone, wires, tools, other people, bare belly, extra arms, extra or missing fingers, black bars, glow effects, speed lines."
SHOTS = {"look": ([T + "lean.png", T + "notice.png", MC], "\n\n".join([p.STYLE, """THE SHOT
A new camera in the same room, same night. 16:9, eye height of his belly, level, 40 mm. He has just STOOD UP from the chair and stands behind the desk. We see him from the top of his hair down to the top of the thighs, where the desk edge cuts him off.
- He stands in the LEFT half: body centre at 36 percent of the width, hair top at 9 percent of the height, room above the hair. Body turned three quarters to the RIGHT, so the outline of chest and belly is drawn against the dark wall on the right and is easy to read. The belly reaches 47 percent of the width.
- Shoulders dropped, weight on both feet. Head bent DOWN, he looks at his own belly over the top of his glasses. Eyebrows slightly up, mouth small and flat under the moustache: a dry 'when did that happen'. Funny because he is calm.
- BOTH ARMS HANG relaxed at his sides. Near arm fully visible, elbow a little bent, hand loose with the thumb toward us and four fingers lightly curled, wrist narrower than the hand. Far arm mostly behind the body.
- The desk is a flat strip across the bottom 24 percent of the picture, its far edge a straight level line, the cloth seen from slightly above. The desk is EMPTY from 42 to 72 percent of the width. At the right end stands the open laptop of image 1, seen from behind and side, lid up, cropped by the right picture edge, with the two black cans of image 1 beside it.
- The chair back of image 1 is just behind him, lower left, pushed away.""", BUILD, SHIRT, ROOM,
"USE OF REFERENCES\nImage 1: his shirt, hair, room, laptop, cans, cloth and light. Image 2: his face from the front. Image 3: model sheet, face and proportions only, ignore its clothes.", NO])),
"flex": ([O + "look.png", T + "notice.png", MC], "\n\n".join([p.STYLE, """THIS IS AN EDIT OF IMAGE 1, a finished film frame. Camera, crop, room, desk, laptop, cans, chair, light, legs, belly, shirt colours and the place where he stands stay identical. ONLY his head and his two arms change.
NEW POSE, one second later: he proves that the muscle is still there.
- NEAR ARM: raised to the side in a classic single biceps flex. Upper arm level with the shoulder, pointing to the LEFT of the picture, elbow bent 80 degrees, forearm going up, fist closed beside his head at temple height with a clear gap to the hair. Fist: four fingers rolled in, thumb folded across the front of them, back of the wrist straight. The wide sleeve has slid back to the shoulder, so the whole upper arm is bare: a big, round, hard biceps peak, a clear triceps underneath, one line between them. Natural strong man, not a bodybuilder, no veins.
- FAR ARM: the hand lies flat and proud on top of his round belly, four fingers together pointing at us, thumb up. The belly stays exactly as round as in image 1.
- HEAD: up again, turned three quarters to the RIGHT and a little down, he looks at a spot on the empty desk at 57 percent of the width. One eyebrow raised, a small smug closed-mouth grin under the moustache.""", BUILD, "USE OF REFERENCES\nImage 1 is the frame to edit. Image 2: his face. Image 3: model sheet, face and proportions only.", NO]))}
if __name__ == "__main__":
    for n in sys.argv[1:]: gen.call(*SHOTS[n], O + n + ".png")
