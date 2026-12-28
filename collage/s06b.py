"""scene 6, second version (his idea): he is awake and working, roku brings the phone to the laptop, he leans back and looks at the ceiling. python3 s06b.py NAME.."""
import sys
import gen, prompts as p
from gen import ROOT
from s02_morning import LAP, MC, LAPTOP
from s04_workshop import CINE, TEE, HIM_TEE, F as F4
from s06_replied import DETAIL, F, F1
NO = "NEVER DRAW: text, letters, numbers, logos, watermarks, panel borders, tools, wires, cables, a phone, a robot, a toy, a bed, a blanket, a second person, headphones, extra or missing fingers, fused fingers, a detached hand, extra arms, a beard, bare chest, lime green, black bars."
def pic(refs, use, blocks, **k): return refs, "\n\n".join([p.STYLE, *blocks, "USE OF REFERENCES\n" + use, *(f"{a.replace('_', ' ').upper()}\n{b.strip()}" for a, b in k.items()), NO])
SHOTS = {
"work_low": pic([F4 + "typing.png", F + "desk.png", MC], "- Image 1 is the same moment from normal height: same man, same black top with pushed-up sleeves, same laptop, mugs, chair, cloth, door and light. Image 2 shows the kind of low camera on the desk cloth and how sharp the cloth is. Take only that from image 2, not its closed laptop, not its bed. Image 3 is his model sheet.", [HIM_TEE, TEE, CINE],
    camera="- A hand's width above the desk top, beside his right elbow, 28mm, 16:9, as a small toy standing on the desk would see it. We look across the cloth to him.",
    composition="""- BOTTOM 44 PERCENT: the indigo block-print desk cloth, sharp, running from the bottom edge back to the far edge. A big EMPTY stage. Nothing at all stands on it in the left 62 percent of the width.
- RIGHT, from 58 to 100 percent of the width, further back and softly out of focus: he sits leaning toward his open laptop, seen from his right side, typing, fully absorbed, face lit by the screen, eyes on the screen. He does not look at us. The open laptop stands in front of him at the far right, partly cut by the right edge.
- LEFT, from 0 to 55 percent, far behind and strongly out of focus: the dark room with the closed door and a small warm cream-shaded lamp glowing at 8 to 16 percent of the width. Calm, dark, empty.""",
    light="- Cool white light from the laptop on his face and forearm. Warm lamp light grazes over the cloth from the left. Everything else deep indigo night."),
"notice": pic([F4 + "typing.png", MC, F4 + "react.png"], "- Image 1 is the finished frame just before. THIS IS AN EDIT OF IT: camera, crop, room, door, chair, laptop, mugs, cloth, clothes, both arms and the light stay identical in position, size and line. Image 2 is his model sheet. Image 3 shows his face up close.", [HIM_TEE],
    change="""- He has stopped typing. The visible hand rests still and flat on the keys: four relaxed fingers seen from the little finger side, no thumb visible, same size and place as before.
- He has lifted his head a little. His eyes no longer look at the screen, they look at something just above the upper left corner of the laptop lid, close in front of him.
- Expression: stunned and touched. Eyes wide and round with a small bright reflection, eyebrows raised high and soft, forehead smooth, NO frown, lips a little apart.
- The space above the laptop lid stays completely empty."""),
"lean": pic([F + "notice.png", MC, F4 + "react.png"], "- Image 1 is the finished frame just before. Camera, crop, room, door, wardrobe, window light, laptop, three mugs and cloth stay identical in position, size and line. Only the man and his chair change. Image 2 is his model sheet. Image 3 shows his face up close.", [HIM_TEE, TEE],
    change="""- He has let himself fall back into his chair and stares at the ceiling, overwhelmed and happy.
- THE CHAIR: the black mesh backrest has tipped back to the left, clearly slanted.
- HIS BODY: leans far back with the chair, chest open and turned up, shoulders loose and low. He is further away from the laptop now, there is a clear gap between him and the lid.
- HIS HEAD: tipped back, the back of the head resting on the top edge of the backrest, chin up, throat visible. The face points UP to the ceiling. We see it from the side and slightly from below: jaw line, thin moustache, nose, glasses, hair falling back and down to the left. Head between 14 and 34 percent of the width and 12 to 42 percent of the height.
- HIS ARMS: hang down loosely beside the chair. Both hands are hidden behind the desk edge, NOT visible.""",
    expression="- Eyes open, soft and shining, looking straight up. Eyebrows loose and raised. A small, real, closed smile that he cannot hold back, light natural blush.",
    light="- Cool white laptop light on throat, chin and chest from the right, warm orange edge on hair and back from the left."),
"ceiling": pic([f"{ROOT}/s06_replied/rejected/ceiling_max.png", F + "lean.png", MC], "- Image 1 is a rough layout seen from the ceiling: use only the place of the desk along the right side, the laptop whose keyboard and trackpad face him on the left, the three mugs and the chair. Its man is wrong. Image 2 is the finished frame just before, seen from the side: the same second, the same fallen-back pose, the same feeling. Image 3 is his model sheet.", [HIM_TEE, TEE, CINE],
    camera="- From the ceiling, looking STRAIGHT DOWN. 35mm, 16:9.",
    composition="""- He LIES back in the tipped chair, he does not stand and does not sit upright. The back of his head rests on the top of the backrest, his face lies flat toward us like on a pillow, fully frontal, between 14 and 36 percent of the width and 26 to 62 percent of the height.
- His body runs from the head to the RIGHT, toward the desk: neck, then the chest and stomach in the black top strongly foreshortened and partly hidden below the chin, then the thighs disappear under the desk edge. Shoulders lie left and right of the head, upper and lower in the picture, both arms hang down into the dark, hands NOT visible.
- The hair falls away from the forehead toward the LEFT edge of the picture, forehead free.
- RIGHT, from 58 percent: the desk from above, laptop with its trackpad toward him, mugs at the top right, the lower right of the cloth empty.""",
    expression="- Overwhelmed quiet happiness, like looking at stars. Both eyebrows equally high and soft, smooth forehead, wide shining eyes looking up past us, small closed smile, light blush. Not cool, not smug, not posing.",
    light="- Soft cool light from the laptop on the right side of face and chest, warm orange lamp edge from the lower left, the floor deep indigo."),
}
SHOTS["ceiling_b"] = ([F + "ceiling.png", MC], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1, the next key frame. Image 2 is his model sheet. Everything not listed under CHANGE stays identical in position, size, line, colour and light.", "CHANGE, ONLY IN HIS FACE\n- He closes his eyes: two soft relaxed curved lines with lashes. The smile grows wide and warm, still with closed lips, cheeks lifted a little, the blush a touch stronger.", NO]))
if __name__ == "__main__":
    for n in sys.argv[1:]: r, t = SHOTS[n]; gen.call(r, t, F + n + ".png", 0)
