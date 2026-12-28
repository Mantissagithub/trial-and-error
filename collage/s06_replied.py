"""scene 6, july: they replied. no args prints, "final NAME.." draws. room, desk and bed_a first, then bed_b from bed_a, then bed_c from bed_b"""
import sys
import gen, prompts as p
from gen import ROOT
from s02_morning import F1, LAP, MC, SOFT_ARMS, LAPTOP
from s04_workshop import CINE, F as F4
DESKNIGHT = """LIGHT AND PLACE
- His own room at night. A cream-shaded table lamp pulled low is the warm key light, everything else falls into deep indigo and violet. Tiny dust motes in the lamp light. Desk with the indigo block-print cloth. He writes code: no tools, no cables, no soldering iron anywhere."""  # the workshop tools belong to scene 4 only
F = f"{ROOT}/s06_replied/final/"; F5 = f"{ROOT}/s05_duel/final/"
HIM = p.HIM.replace(" Black over-ear headphones resting round his neck.", " No headphones."); assert HIM != p.HIM
NO = "NEVER DRAW: text, letters, numbers, logos, watermarks, panel borders, a robot, a toy, a second person, a phone, extra or missing fingers, fused fingers, extra arms or legs, a beard, bare chest, lime green, black bars."
def pic(refs, use, blocks, **k): return refs, "\n\n".join([p.STYLE, *blocks, "USE OF REFERENCES\n" + use, *(f"{a.replace('_', ' ').upper()}\n{b.strip()}" for a, b in k.items()), NO]), 0
def edit(src, change, keep): return [F + src + ".png", MC], "\n\n".join([p.STYLE, HIM, f"THIS IS AN EDIT OF IMAGE 1. Image 2 is his model sheet. Everything not listed under CHANGE stays identical in position, size, line and colour: {keep}.", "CHANGE\n" + change, NO]), 0
SHOTS = {
"room": pic([F1 + "3b_lamp_on.png", F5 + "asleep.png", MC], "- Image 1 is the room and the exact camera. This is an edit of it: keep camera, crop, every piece of furniture, curtain, window with rain and grille, shelf, rug, chairs, mug, lamp. Image 2 shows how he looks asleep. Image 3 is his model sheet.", [HIM],
    change="""- He is now asleep in the bed on the right: his head rests on the pillow at the far end near the wall, face turned toward us, messy black hair, eyes closed. The indigo bed sheet is pulled over his body up to his shoulders, so the bed shows one long soft body shape under the cloth, coming toward us. One hand in a black sleeve hangs relaxed over the edge of the mattress.
- The phone and its cable on the bed are gone.
- The laptop on the desk is his heavy black 16 inch one and is CLOSED, a thick flat black slab lying in the middle of the desk. No screen, no cyan light anywhere in the room.
- The rest of the desk top is empty except for the lamp, the humidifier and the mug. The floor between desk and bed is empty.""",
    light="- Only light: the small cream-shaded lamp on the desk, warm and low. It lights the desk cloth, a soft pool of floor and the near edge of the bed. Everything else sinks into deep indigo night. Quiet and still."),
"desk": pic([F5 + "asleep.png", F5 + "king.png", LAP + "lap_front34.png", F1 + "3b_lamp_on.png"], "- Images 1 and 2 are the same desk at night in finished frames: copy the indigo block-print cloth, lamp, mood and line work, never the person. Image 3 is the laptop. Image 4 is the whole room, to know what stands behind.", [LAPTOP.replace("opened to about 110 degrees", "completely CLOSED flat on the base in this picture"), CINE, DESKNIGHT],
    camera="- Very low, a hand's width above the desk top, the height of a small toy standing on it, 28mm, 16:9. We look along the empty cloth toward the room.",
    composition="""- LOWER 45 PERCENT: the desk top with its indigo block-print cloth, running from the bottom edge back to a clear straight far edge at 55 percent from the top. It is a big empty stage. Nothing stands on the front two thirds.
- FAR LEFT, 0 to 24 percent of the width: the base and the glowing cream shade of the table lamp, cut by the top edge.
- LEFT BEHIND, 20 to 46 percent: the closed laptop as a thick flat black slab at the back of the desk.
- FAR RIGHT, 88 to 98 percent: one plain white mug at the back.
- BEHIND THE DESK: the dark room, out of focus. No person. The space above the desk from 45 to 88 percent of the width is calm, dark and empty.""",
    light="- Warm lamp light spreads over the cloth from the left and fades to deep indigo at the right."),
"desk": ([f"{ROOT}/s06_replied/rejected/desk_tools.png"], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, lamp, closed laptop, white mug, block-print cloth and its pattern, dark blurred room, light.", """CHANGE
- Remove these objects completely: the soldering iron with its stand and cable, the wire spool, the coil of red and black wires, the pliers, the screwdriver and the small round metal tray. Where they were, only the empty cloth with its flower pattern and the dark blurred room behind it.
- The desk now holds only three things: the lamp, the closed laptop and the white mug.""", NO]), 0),
"room_end": ([F + "room.png", MC], "\n\n".join([p.STYLE, HIM, "THIS IS AN EDIT OF IMAGE 1. Image 2 is his model sheet. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, crop, every piece of furniture, lamp, window, rain, desk, closed laptop, mug, bed, pillow, the shape of the blanket.", """CHANGE
- His face only: he still sleeps with closed eyes, but now happy. Eyebrows relaxed and soft, no frown, mouth closed in a small content smile under the moustache.
- The arm that hung over the edge of the bed now lies on top of the blanket in front of his chest, black sleeve down to the wrist, the hand with four fingers and a thumb resting on a dark smartphone that lies on the blanket. The phone screen is off.""", NO.replace(", a phone", "")]), 0),
"bed_a": pic([F5 + "asleep.png", F1 + "3b_lamp_on.png", MC, F4 + "react.png"], "- Image 1 shows him asleep in a finished frame: match face, glasses, hair, line work and light. Image 2 shows his bed, pillow and indigo sheet. Image 3 is his model sheet. Image 4 shows his face up close.", [HIM, SOFT_ARMS, CINE],
    camera="- Beside the bed at the height of the mattress, 40mm, 16:9. We look straight at the side of the bed.",
    composition="""- LEFT 50 PERCENT: he lies on his side facing us, head on the white pillow, face between 16 and 40 percent of the width and 30 to 70 percent of the height. The indigo sheet covers him from the shoulder down, his body goes back and to the left behind him.
- RIGHT 50 PERCENT: the empty flat mattress with the smooth indigo sheet, its surface at 74 percent from the top, a clear level stage. Nothing lies on it.
- BOTTOM: the wooden side of the bed. BEHIND: plain dark wall, out of focus.""",
    his_pose="- Cheek pressed into the pillow, glasses still on and pushed crooked, one relaxed hand in a black hoodie sleeve lying in front of his chin, four fingers and a thumb. Black hoodie with the hood lying loose behind his neck.",
    his_expression="- Deeply asleep, mouth a little open, eyebrows relaxed, very messy hair.", light="- Dim warm lamp light from far behind on the right touches his hair and the edge of the sheet. The rest is deep indigo night."),
"bed_b": edit("bed_a", """- He has just been woken and is reading something bright in front of him on the right. He has lifted his head and shoulders and leans on the elbow of the lower arm, his face now between 18 and 42 percent of the width and 20 to 62 percent of the height, turned toward the RIGHT side of the picture in three-quarter view.
- The other hand pushes his glasses straight at the side of the frame, thumb below, first finger above. Hair flattened on the pillow side.
- Expression: eyes wide open looking to the right and slightly down, eyebrows raised, lips slightly parted. He cannot believe what he reads.
- Light: a soft cool white phone light from the right on his face, glasses, hand and the front of the sheet. Lenses stay clear so both eyes are fully visible.""", "camera, bed, pillow, sheet on the right half, mattress line, wooden side, dark wall, hoodie, drawing style"),
"bed_c": edit("bed_b", """- He is hiding a smile: with both hands he has pulled the indigo bed sheet up over his mouth and nose, fingers curled over its upper edge, four fingers visible on each hand. Only his glasses, eyes, eyebrows, forehead and messy hair look out above it.
- His eyes are squeezed into two happy curved arcs by the smile, eyebrows up and soft. A light natural warm blush on the top of his cheeks just above the sheet.""", "camera, position and size of his head, hair, glasses, hoodie, bed, pillow, empty mattress on the right, light, dark wall, all outlines"),
}
SLEEP = """HOW HE SLEEPS
- Truly asleep and heavy: eyes closed, eyebrows completely relaxed and flat, NO frown, no crease between the brows, mouth soft and slightly open, cheek pressed out of shape by what it lies on, hair flattened on that side and messy on the other.
- Both hands and all fingers are completely hidden. No hand is visible anywhere in the picture."""
LOW = """CAMERA AND DEPTH
- Very low camera just above the surface, 32mm, 16:9, like a small toy would see the scene. The front is a wide empty surface that runs toward us, slightly out of focus at the very bottom edge. He is in the middle distance, the room far behind him is soft and dark."""
SHOTS |= {
"desk_low": pic([F5 + "asleep.png", LAP + "lap_front34.png", F1 + "3b_lamp_on.png", MC], "- Image 1 is the same moment from an older camera: keep his hoodie, the laptop, cloth, lamp and night mood, NOT its camera, pose or hands. Image 2 is the laptop. Image 3 is the room. Image 4 is his model sheet.", [HIM, SLEEP, LAPTOP, CINE, DESKNIGHT, LOW],
    composition="""- BOTTOM 42 PERCENT: empty indigo block-print desk cloth running from the bottom edge into the depth. A big empty stage, nothing stands on it.
- RIGHT HALF: his open laptop stands on the cloth in the middle distance, facing us almost straight on, only slightly turned to the left. The screen is a clean four-sided shape from 53 to 88 percent of the width and from 14 to 54 percent of the height. Keyboard seen very flat below it.
- LEFT HALF, a little behind the front edge of the laptop: he sits at the desk and has collapsed forward onto it. His head lies sideways on his folded arms, face toward us and toward the laptop, between 18 and 42 percent of the width and 28 to 58 percent of the height. Long black hoodie sleeves are folded under his cheek, the hands are buried under the sleeves.
- FAR LEFT BEHIND HIM: the cream-shaded lamp and one white mug, softly out of focus.""",
    the_screen="- THE SCREEN IS A BLANK SHEET: one flat, even, very dark grey rectangle with four sharp visible corners. Nothing on it, nothing overlaps it.",
    glasses="- He still wears his glasses, pushed up crooked by his arm.",
    light="- The laptop screen throws a soft cool light on his face, nose and the front of the sleeves from the right. The warm lamp behind on the left gives only a thin orange edge on his hair and shoulder on the LEFT side. The rest is deep indigo."),
"bed_low": pic([F + "bed_a.png", F + "room.png", MC, F4 + "react.png"], "- Image 1 is the same moment from an older camera: keep line work, pillow, indigo sheet and night mood, NOT its camera, pose, frown or hand. Image 2 is the room, to know where bed and lamp are. Image 3 is his model sheet. Image 4 shows his face up close.", [HIM, SLEEP, CINE, LOW],
    composition="""- BOTTOM 38 PERCENT and the whole LEFT 45 PERCENT: the empty mattress with its smooth indigo sheet and a few soft folds, running from the bottom edge into the depth. A big empty stage.
- RIGHT: he lies on his side in bed, facing us and the empty left side. His head sinks deep into the white pillow, face between 54 and 76 percent of the width and 24 to 60 percent of the height. The thick indigo blanket is pulled up to his chin and covers everything else: shoulder, arms, hands. Behind him the blanket makes one soft long hill to the right edge.
- On the sheet right in front of the pillow lie his black glasses, folded.
- FAR LEFT, very soft: the bedside view of the desk with the warm cream-shaded lamp between 6 and 18 percent of the width.""",
    glasses="- He does NOT wear his glasses. His face is bare, with the thin moustache.",
    light="- KEY: a soft cool white light from a small screen comes from the lower left in front of him and lights his face, the pillow edge and the folds in front. RIM: the warm lamp far behind on the LEFT gives a thin orange edge on the LEFT side of his hair and pillow only. No orange on the right. Everything else deep indigo."),
"bed_low_b": ([F + "bed_low.png", F + "bed_b.png", MC], "\n\n".join([p.STYLE, HIM, SOFT_ARMS, "THIS IS AN EDIT OF IMAGE 1. Image 2 shows how his hand holds the glasses. Image 3 is his model sheet. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, bed, empty mattress on the left, pillow, blanket hill behind him, lamp, dark room, direction of both lights.", """CHANGE
- He has just been woken. He has lifted his head and shoulders off the pillow, leaning on an elbow that is hidden under the blanket, the blanket still round his shoulders over the black hoodie. His face is now between 52 and 74 percent of the width and 14 to 50 percent of the height, turned to the LEFT toward the light in three-quarter view.
- He wears his glasses now. One hand holds them at the outer corner of the frame: thumb below, bent first finger above, the other three fingers loosely curled, slim natural wrist in a black cuff. The other hand stays hidden under the blanket. The folded glasses on the sheet are gone.
- Expression: sleepy and stunned, eyes wide and fixed on the light, eyebrows raised, NOT angry, lips a little apart. Hair flattened on one side.""", NO]), 0),
"bed_low_c": ([F + "bed_low_b.png", F + "bed_c.png", MC], "\n\n".join([p.STYLE, HIM, "THIS IS AN EDIT OF IMAGE 1. Image 2 shows the gesture. Image 3 is his model sheet. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, position and size of his head, hair, glasses, bed, empty mattress, pillow, lamp, both lights.", """CHANGE
- With both hands he has pulled the blanket up over his nose and mouth to hide a smile. Four relaxed fingers of each hand curl over the edge of the blanket, thumbs hidden behind it. Natural slim hands, smaller than his face.
- Eyes squeezed into two happy curved arcs, eyebrows up and soft, a light natural warm blush on the cheeks just above the blanket.""", NO]), 0),
"room_ng": ([F + "room.png"], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1. Everything stays identical in position, size, line and colour.", """CHANGE
- Only his face: he no longer wears glasses. Bare face with closed eyes, relaxed eyebrows, no frown, same moustache.
- The arm hanging over the edge of the bed is gone, the blanket covers it.""", NO]), 0),
"room_end_ng": ([F + "room_end.png"], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1. Everything stays identical in position, size, line and colour, also his hand and the phone.", "CHANGE\n- Only his face: he no longer wears glasses. Bare face, closed eyes, relaxed eyebrows, the same small content smile under the moustache.", NO.replace(", a phone", "")]), 0),
}
X = f"{ROOT}/s06_replied/rejected/"
DETAIL = """FINISH, THIS IS A HERO FRAME
- The most carefully finished drawing of the film, like a key visual from a feature film. Everything below in crisp clean ink, never noisy, never photographic.
- HAIR: many separate curved locks with their own highlight and shadow shape, a few loose single strands crossing the forehead, clean short fade at the side.
- FACE: correct anatomy. Fine eyelid crease, separate lashes, small shadow under the lower lip, soft shadow of the hair on the forehead, thin moustache made of short strokes, a believable ear with inner folds, three clear tones on the skin: light, half tone, shadow.
- CLOTH: folds that start at the pressure points and follow the body below, ribbed cuffs and seams with fine stitches, quiet woven texture. The pillow is dented where the head lies.
- LIGHT: every form has a readable light side, core shadow and thin rim light. Contact shadows where things touch."""
def hero(refs, use, blocks, **k): r, t, c = pic(refs, use, [DETAIL, *blocks], **k); return r, t, c
FLAT = "- Eyebrows lie flat, wide apart and completely loose, their inner ends NOT pulled down or together. Smooth forehead. He looks peaceful and a little silly, never angry or worried."
SHOTS |= {
"desk_low": hero([X + "desk_low_xhigh.png", MC, F4 + "react.png", LAP + "lap_front34.png"], "- Image 1 is the approved layout: copy camera, crop, his position, the laptop and its screen position, lamp, mug, window, curtain and the empty cloth in front exactly. Redraw it with far more finish. Image 2 is his model sheet. Image 3 shows his face up close. Image 4 is his laptop.", [HIM, SLEEP, CINE, DESKNIGHT],
    changes_against_image_1="- " + FLAT[2:] + "\n- His cheek really rests with weight on the folded sleeve, the cheek pushed up a little toward the eye. Glasses pushed up crooked by the arm, one lens catching a soft reflection.\n- The cloth pattern in front stays sharp in the middle distance and only softens near the bottom edge.",
    the_screen="- THE SCREEN IS A BLANK SHEET: one flat, even, very dark grey rectangle with four sharp visible corners. Nothing on it, nothing overlaps it.",
    light="- Cool screen light from the right on his face and sleeve, thin orange lamp edge only on the LEFT side of hair and shoulder."),
"bed_low": hero([X + "bed_low_xhigh.png", MC, F4 + "react.png"], "- Image 1 is the approved layout: copy camera, crop, his position, pillow, blanket hill, folded glasses, lamp, desk, window and the big empty mattress in front exactly. Redraw it with far more finish. Image 2 is his model sheet. Image 3 shows his face up close.", [HIM, SLEEP, CINE],
    changes_against_image_1="- " + FLAT[2:] + "\n- Head sinks deeper into the pillow, cheek squashed a little against it, mouth slightly open. The blanket is tucked right up under his chin and lies with weight on shoulder and hip.\n- He wears no glasses.",
    light="- KEY: soft cool white light from a small screen at the lower left lights the face, pillow edge and nearest folds. RIM: thin orange lamp edge only on the LEFT side of hair and pillow. No orange on the right."),
"bed_low_b": hero([X + "bed_low_b_xhigh.png", F + "bed_low.png", MC, F4 + "react.png"], "- Image 1 is the approved pose and layout: copy camera, crop, pose, position. Image 2 is the finished frame just before: match its finish, pillow, blanket, room and light so that both cut together. Image 3 is his model sheet. Image 4 shows his face up close.", [HIM, SOFT_ARMS.replace("Sleeves pushed up and bunched just below the elbows.", "Sleeves are long, down to the wrist."), CINE],
    expression="- Just woken, stunned, touched. Eyes wide and round, looking at the light on the left, a small bright reflection in each eye. Eyebrows RAISED high and soft in the middle, forehead lifted. Lips a little apart. Never angry, never a frown. Hair flattened on the pillow side, a faint pillow crease on the cheek.",
    the_hand="- One hand only: it holds the outer corner of the glasses frame on the left of the picture. Thumb below, bent first finger above, the other three fingers loosely curled behind each other, slim natural wrist, black ribbed cuff. The hand is smaller than his face. The other arm stays under the blanket.",
    light="- Cool white screen light from the lower left on face, hand, lenses edge and pillow. Lenses stay clear. Thin orange lamp edge only on the LEFT."),
"bed_low_c": hero([F + "bed_low_b.png", F + "bed_c.png", MC], "- Image 1 is the finished frame just before: this is an EDIT of it. Camera, crop, room, lamp, pillow, mattress, blanket hill, position and size of his head, hair and glasses stay identical. Image 2 only shows the gesture. Image 3 is his model sheet.", [HIM, CINE],
    change="- With both hands he has pulled the edge of the blanket up over nose and mouth to hide a big smile. The blanket hangs from his hands in soft folds.\n- Eyes squeezed into two happy curved arcs, eyebrows up and soft, light natural warm blush on the cheeks just above the blanket.",
    the_hands="- Two hands, each smaller than his face, one left and one right of his nose. Four relaxed fingers of each hand curl over the blanket edge, different natural lengths, short nails, thumbs hidden behind the cloth, black ribbed cuffs below.",
    light="- Exactly the light of image 1."),
}
if __name__ == "__main__":
    for n in sys.argv[2:] or SHOTS: r, t, c = SHOTS[n]; print(f"== {n}\n{t}\n") if len(sys.argv) < 3 else gen.call(r, t, F + n + ".png", c, quality="xhigh")
