"""scene 3, june: six masters teach roku.  same use as s02_morning.py: no args prints, "final NAME.." draws.
the line-up is drawn first and is the model sheet for every lesson after it"""
import os, sys
import gen, prompts as p
from gen import ROOT
from s02_morning import V, RK, F1, ROKU_CALM, F as F2
F = f"{ROOT}/s03_masters/final/"
MASTERS = """THE SIX MASTERS (original characters, each with a completely different silhouette, all adults, all drawn with the same dignity)
1. THE GUIDE: a tall, calm old woman, silver hair in a high bun with one wooden pin, long sage-green robe with very wide sleeves, bare hands held open in front of her, palms up. Tall narrow silhouette like a candle.
2. THE WARDEN: a huge broad man around fifty, shaved head, short grey beard, thick bare forearms with cloth wraps, dark navy training jacket, a long straight wooden staff held upright in his right hand. Silhouette like a wide square block.
3. THE MANY: a slim young man with a loose dark ponytail, long pale violet coat split into four tails that float, narrow eyes half closed, hands hidden in his sleeves. Silhouette like smoke, with pointed tips.
4. THE SCRIBE: a short, round, cheerful elderly man, bald on top with white side hair, round spectacles pushed up on his forehead, ink-stained cream work apron over a brown robe, a brush as tall as himself held like a spear. Round silhouette.
5. THE STRANGER: a very tall lean woman from far away, dark brown skin, long braids tied back, a heavy patchwork travel cloak in rust red and teal, a leather strap across her chest holding wooden blocks of many different sizes. Triangular silhouette because of the cloak.
6. THE GOLDSMITH: a strong compact woman around forty, black hair in a short messy bob with one gold streak, leather goldsmith's apron over a black sleeveless top, one arm in a long gold-plated gauntlet, a small hammer in the other hand. Sharp angular silhouette."""
NIGHT = """LIGHT
- Night, heavy June rain outside. Warm orange light from round paper lanterns above and behind, cool indigo shadows, small lime accents only where ROKU's own light falls.
- Same palette family as the finished film frames: indigo, violet, warm orange, lime. No daylight."""
STYLE_REF = "is a finished frame of the film: match its line weight, cel shading, halftone and thin red and cyan edges. Ignore its content."
SHOTS = {
"masters": ([F1 + "4d_smirk.png", F2 + "write.png"], "\n\n".join([p.STYLE, MASTERS, f"""USE OF REFERENCES
- Images 1 and 2: each {STYLE_REF} Do not draw the young man or the robot from them.""", """OUTPUT
- The six masters only, on a fully transparent background. No floor, no wall, no cast shadow, no glow outside the outlines.""", """CAMERA AND LAYOUT
- Straight on, camera at waist height, no perspective distortion, 16:9.
- One row of six full-body figures from head to feet, in the order 1 to 6 from left to right, evenly spaced, none touching or overlapping. Whole weapons, whole cloaks and all feet are inside the frame with a small margin.
- Real height differences: the Stranger is the tallest and fills 88 percent of the frame height, the Guide 84, the Warden 82, the Many 78, the Goldsmith 72, the Scribe 56. All feet stand on the same ground line at 95 percent from the top.""", """POSES
- Each stands still and faces us, weight on both feet, serious and patient, like teachers waiting for a student. The Scribe has a small smile.
- Hands: every visible hand has exactly four fingers and one thumb in a natural grip. The Warden's right hand wraps round the staff at chest height, his left arm hangs down with a loose fist. The Scribe holds his brush with both hands, one above the other.
  The Stranger's hands rest on the strap across her chest. The Goldsmith's plain hand holds the hammer low at her side, her gold gauntlet hand is on her hip.""", NIGHT, """NEVER DRAW: text, letters, numbers, symbols on clothes, logos, a real celebrity, a known anime or game character, a uniform look, extra fingers, extra limbs, floating weapons, glasses on anyone except the Scribe, headphones, robots, a seventh person."""]), 1),
"dojo": ([F1 + "4d_smirk.png", F1 + "3b_lamp_on.png"], "\n\n".join([p.STYLE, f"""USE OF REFERENCES
- Images 1 and 2: each {STYLE_REF}""", """THE PLACE
- The inside of a large old wooden training hall at night, completely empty of people. It should feel like his own room turned into a dojo: the back wall has the same big two-pane window with the same white grille of vertical bars and small diamonds as image 2, but three times wider, with rain running behind it.
- Floor: long polished dark wooden boards running toward us, faint reflections of the lanterns.
- Left and right: thick dark wooden posts, plain indigo plaster walls between them, blank. On the right wall one long empty horizontal wooden rail for hanging scrolls.
- Above: heavy beams with six round paper lanterns hanging in one row across the hall, evenly spaced, glowing warm orange, blank.
CAMERA
- Straight on, exactly symmetrical, camera low at knee height, 28mm, 16:9. The floor line meets the back wall at 62 percent from the top. The centre of the hall is open and free.""", NIGHT, "NEVER DRAW: people, robots, animals, statues, weapons, text, letters, numbers, signs, flags, logos, furniture, a clock, a calendar, a chessboard, tatami with borders, cherry blossoms."]), 0),
}
# ---- the chess seed for scene 2: may 8, 3:40 in the morning, he starts kibitzer
BOARD = """THE CHESSBOARD
- An ordinary wooden board, dark brown and cream squares, plain brown wooden frame, standing flat on the indigo block-print cloth. Exactly eight by eight squares, a dark square in the near left corner as seen from the white side.
- Simple classic turned wooden pieces, cream for white and near-black for black, all standing on their starting squares except where described. No letters or numbers on the frame."""
CH_KEEP = "camera, crop, board, every other piece, cloth, lamp light, window, ROKU's body, head, eyes and legs, background and all outlines"
SHOTS["chess_a"] = ([RK, F1 + "4d_smirk.png", V + "/set/props_sheet.png"], p.shot(p.ROKU, ROKU_CALM, BOARD,
    use_of_references="Image 1 is ROKU's model sheet. Image 2 is a finished frame of the film: match its style, desk cloth, window and the look of ROKU. Do not draw the young man. Image 3 shows the chess set, second row, second item.",
    camera="Close-up at the height of the pieces, slightly above them, 40mm, 16:9. We look across the board from the side of the black pieces toward white.",
    composition="The board fills the lower half of the frame, its near edge cut off by the bottom. A few black pieces stand big, dark and slightly blurred in the near foreground at the left and right edges. ROKU is behind the white pieces in the centre of "
        "the frame, about three times as tall as the white king, body from 24 to 66 percent of the frame height. Soft dark room behind, the rainy window out of focus, warm lamp glow from the left.",
    roku_pose="Kneeling behind the white pieces and leaning over them, looking down at one pawn with total concentration.\n- Its arm on the RIGHT side of the frame reaches forward over the white pieces, elbow bent. The metal fist rests on top of the white "
        "king's pawn, the pawn in front of the white king, which still stands on its starting square in the second row.\n- Its other fist rests on its own knee.",
    light="Night. Warm orange lamp light from the left on the wood and on ROKU, cool indigo shadows, lime light from ROKU's eyes on the tops of the nearest white pieces."), 0)
SHOTS["chess_b"] = ([F + "chess_a.png"], "\n\n".join([p.STYLE, p.ROKU, BOARD, f"THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line and colour: {CH_KEEP}.",
    """CHANGE
- The white king's pawn has moved straight forward toward us by exactly two squares and stands alone in the middle of the board. Its old square is empty.
- ROKU's arm on the right side of the frame is stretched further forward, so the metal fist is still resting on top of that same pawn. Nothing else moves.""", p.NEVER]), 0)
R3 = lambda n: F + f"ref_{n}.png"; LOOK = F1 + "4d_smirk.png"
FLOOR = """OUTPUT
- Only the figures and the props named below, on a fully transparent background. No room, no floor, no walls, no lanterns, no cast shadow, no glow outside the outlines, no speed lines."""
STUDENT = """ROKU'S SIZE HERE
- ROKU is a small student: standing, the top of its gold comb reaches the hip of an average adult."""
NOT = "NEVER DRAW: text, letters, numbers, logos, watermarks, panel borders, extra or missing fingers, extra arms or legs, human hands on ROKU, gloves or trousers on ROKU, floating weapons, blood, a second robot, any person not named here."
def lesson(who, desc, camera, comp, act, expr, props=""):
    return ([R3(who), RK, LOOK], "\n\n".join(x for x in [p.STYLE, p.ROKU, ROKU_CALM, STUDENT, f"THE MASTER (copy image 1 exactly: same face, hair, clothes, colours and body)\n{desc}", "USE OF REFERENCES\n- Image 1 is the master. Image 2 is ROKU's model sheet. Image 3 " + STYLE_REF + " It also shows ROKU's finished look. Do not draw its young man.",
        FLOOR, "CAMERA\n" + camera, "COMPOSITION\n" + comp, "ACTION, LIMB BY LIMB\n" + act, "EXPRESSIONS\n" + expr, "PROPS\n" + props if props else "", NIGHT, NOT] if x), 1)
def step(src, change, keep): return ([F + src + ".png"], "\n\n".join([p.STYLE, p.ROKU, ROKU_CALM, f"THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line and colour: {keep}, every outline and the transparent background.", "CHANGE\n" + change, NOT]), 1)
SHOTS |= {
"trb_a": lesson("guide", "- Tall calm old woman, silver bun with one wooden pin, long sage-green robe with very wide sleeves.", "- Eye level of ROKU, slightly from below, 40mm, three-quarter view from the front left, 16:9.",
    "- One tight group in the centre, from 24 to 76 percent of the width and from 5 to 96 percent of the height, everything fully inside the frame.",
    """- The Guide kneels on both knees directly behind ROKU, back straight, her wide robe spread around her knees, leaning over it like someone teaching a child to hold a brush.
- Her RIGHT hand (left side of the frame) holds ROKU's wrist cuff on that side from outside and lifts that arm forward: ROKU's arm is straight out at shoulder height in a boxing jab, fist closed, knuckles forward.
- Her LEFT hand (right side of the frame) holds ROKU's other cuff and keeps that fist beside its body, elbow bent, as a guard.
- Each of her hands shows four fingers and a thumb wrapped gently round the yellow cuff.
- ROKU stands in a small fighting stance, one boot forward, knees slightly bent, letting itself be moved like a puppet.""", "- She looks down at ROKU's fist with a soft patient smile. ROKU's round eyes look at its own fist, surprised."),
"trb_b": step("trb_a", """- She has let go. Both her hands are now open, palms up, a hand's width away from ROKU's arms on both sides, fingers relaxed, exactly four fingers and one thumb each.
- ROKU keeps the same jab and guard completely by itself, now with a firmer, slightly deeper stance.
- ROKU's eyes look straight ahead, bright and confident. Her smile is a little wider.""", "her body, face angle, hair, robe, position of the knees, ROKU's body position and size"),
"tropd": lesson("warden", "- Huge broad man around fifty, shaved head, short grey beard, dark navy training jacket and trousers, cloth wraps on forearms and shins, long straight wooden staff.", "- Low, near the floor, 28mm wide angle, side view with both figures in profile facing each other, 16:9.",
    "- ROKU on the left at 30 percent of the width, the Warden on the right at 68 percent. The staff is the line between them. Everything is fully inside the frame, from 5 to 96 percent of the height.",
    """- ROKU lunges from the left: back leg stretched, front knee bent, its near arm punching straight forward and up. Its metal fist hits the middle of the staff.
- The Warden stands in a deep wide stance facing left, both knees bent, and holds the staff vertically in front of his chest with both hands, left hand high, right hand low, four fingers and a thumb wrapped round it each. The staff does not bend. He gives a hard, solid block.
- A small star-shaped impact spark in white and lime exactly where the metal fist touches the wood.""", "- The Warden: stern, one eyebrow a little raised, respectful. ROKU: both eyes narrowed with effort."),
"eopd": lesson("many", "- Slim young man, loose dark ponytail, long pale violet coat split into four floating tails, violet under-robe, narrow half closed eyes.", "- Straight on, slightly from below, 40mm, 16:9.",
    "- Only THE MASTER is in this drawing, no ROKU. He is centred, full body, from 4 to 96 percent of the height, coat tails spread to both sides from 22 to 78 percent of the width, all tips inside the frame.",
    """- He floats a little above the ground on the tip of one shoe, the other knee raised, body in a soft S-curve like smoke.
- One arm is stretched to the left side of the frame, the other is raised above his head on the right, both hands open, palm outward, four fingers and one thumb each, elegant and relaxed.
- The ponytail and all four coat tails curl outward like drifting smoke with thin pointed ends.""", "- Eyes just opening, pale violet irises, a tiny amused smile, head tilted as if he cannot decide."),
"skd_a": lesson("scribe", "- Short round cheerful elderly man, bald on top with white side hair, white moustache, round spectacles pushed up on his forehead, ink-stained cream apron over a brown robe, a brush as tall as himself.", "- Straight on, 40mm, eye level of the Scribe, 16:9.",
    "- A tall blank paper banner stands upright in the centre in a simple wooden frame, from 36 to 64 percent of the width and 5 to 90 percent of the height. ROKU is on its left side at 22 percent, the Scribe on its right side at 78 percent. Everything is fully inside the frame.",
    """- On the banner are exactly four thick black ink brush strokes, one below the other, like simple bars. The first, second and fourth are clean, straight and strong. The third is badly wrong: crooked, shaky and dripping.
- ROKU stands sideways to us, holding a normal small brush in the fist nearest the banner, arm just lowered after painting, black ink spots on its metal fist.
- The Scribe stands on the right and holds his giant brush in both hands, one above the other, the wet tip raised and pointing at the crooked third stroke but not touching it yet.""", "- The Scribe: a warm knowing smile, one eye half closed as if measuring. ROKU: worried eyes, looking at the bad stroke.", "- The strokes are plain bars, not letters and not characters of any language."),
"skd_b": step("skd_a", """- The crooked third stroke is gone. In its place is one clean, straight, strong stroke of the same size as the others, painted in shining LIME green instead of black. The other three black strokes are exactly the same as before.
- The tip of the Scribe's giant brush touches the right end of this lime stroke, and the bristles are lime.
- ROKU's eyes are wide and round, amazed. The Scribe's smile shows a little more.""", "banner, wooden frame, the first, second and fourth stroke, both bodies, clothes, hands, ROKU's brush"),
"uld_a": lesson("stranger", "- Very tall lean woman, dark brown skin, long braids tied back, gold earrings, heavy patchwork travel cloak in rust red, teal and cream, leather strap across her chest.", "- Straight on, from slightly above, 40mm, 16:9.",
    "- They sit on the ground facing each other: ROKU on the left at 20 percent of the width, the Stranger on the right at 80 percent. Between them on the ground lie two separate rows of blocks, one in front of each of them. Everything is fully inside the frame, from 6 to 95 percent of the height.",
    """- The Stranger sits cross-legged, cloak spread around her, body turned toward ROKU, leaning forward. Her near hand holds one wooden block between thumb and fingers above her row, her other hand rests on her knee.
- ROKU sits with its legs stretched out in front, leaning forward, one metal fist holding one small grey metal cube above its own row, the other fist on the ground.
- HER ROW: six light WOODEN blocks standing side by side, all of different heights, in a random messy order.
- ROKU'S ROW: six dark grey METAL blocks standing side by side, also six different heights, in another random messy order. The two rows look nothing alike.""", "- The Stranger: curious, friendly, serious eyes. ROKU: confused, one eye a little smaller than the other."),
"uld_b": step("uld_a", """- Both rows of blocks are now sorted by height, the tallest nearest to the back and the smallest in front, like two matching staircases. The six wooden blocks and the six metal blocks now have exactly the same staircase shape and stand mirrored to each other.
- The Stranger has put her block down: her near hand is open above the finished row, palm down, four fingers and one thumb.
- ROKU has put its cube down too, its fist is raised in a small happy fist beside its body. Its eyes are round and bright. The Stranger smiles.""", "both bodies, their positions, faces, hair, cloak, strap, legs, and the number, size and material of the blocks"),
"gold": lesson("smith", "- Strong compact woman around forty, short messy black bob with one gold streak, gold hoop earrings, brown leather goldsmith's apron over a black sleeveless top, one arm in a long gold-plated gauntlet, small hammer.", "- Slightly from below, 35mm, three-quarter view, 16:9.",
    "- A round wooden anvil block stands in the centre at 50 percent. The Goldsmith is behind it on the right at 62 percent, ROKU in front on the left at 30 percent. Everything is fully inside the frame, from 4 to 96 percent of the height.",
    """- On the anvil lies a flat round disc made of about eight puzzle-like pieces, half of them light wood, half of them dark grey metal. All pieces fit together perfectly and the seams between them are filled with bright glowing gold.
- The Goldsmith has just struck: her plain hand holds the hammer with its head touching the rim of the disc, her gauntlet hand holds the disc steady on the other side, metal fingers spread, four fingers and one thumb on each hand.
- Bright gold sparks fly up from the point where the hammer hits.
- ROKU leans over the anvil from the left with both fists on its edge, looking at the disc. Warm gold light from the disc shines on the front of its body, its fists and its fan.""", "- The Goldsmith: concentrated, proud half smile. ROKU: eyes wide and shining."),
}
BELT = "- Round the lower part of its box body ROKU wears a plain cream cloth belt, tied in front with one flat knot, two short ends hanging down. Along the belt sit six small round cords tied as knots in six colours: sage green, navy blue, violet, cream white with a black dot, rust red, gold."
SHOTS["bow"] = ([RK, LOOK], "\n\n".join([p.STYLE, p.ROKU, ROKU_CALM, "USE OF REFERENCES\n- Image 1 is ROKU's model sheet. Image 2 shows its finished look in the film. Do not draw the young man.", "OUTPUT\n- ROKU alone on a fully transparent background. No floor, no shadow, no glow outside its outline.", """CAMERA AND COMPOSITION
- Straight on, camera low, 40mm, 16:9. ROKU is centred and fills 80 percent of the frame height, fully inside the frame.""", """POSE
- A respectful martial arts bow toward us. Both boots together, legs straight, the box body tipped forward about 30 degrees from the hips so we see a little of its top edge with the gold comb.
- Both arms are in front of its body: the right metal fist is pressed into the other open metal hand, dark blocky fingers folded over the fist, elbows out to both sides.
""" + BELT, "EXPRESSION\n- Both lime eyes are closed, drawn as two short glowing lime curves.", NIGHT, NOT]), 1)
from s02_morning import MC, SOFT_ARMS
SHOTS["watch"] = ([MC, LOOK, V + "/set/props_sheet.png", F2 + "pov_desk.png"], "\n\n".join([p.STYLE, p.HIM, SOFT_ARMS, "USE OF REFERENCES\n- Image 1 is his model sheet. Image 2 is the finished look of his face, hair, forearms and hands. Image 3, second row second item, is his chessboard. Image 4 shows his white mug.", "OUTPUT\n- Him, the chessboard and the mug only, on a fully transparent background. No room, no floor, no shadow, no robot.", """CAMERA AND COMPOSITION
- Eye level of a sitting person, 40mm, three-quarter view, 16:9. He is at 42 percent of the width, his whole body from hair to shoes inside the frame, from 4 to 94 percent of the height. The chessboard lies on the ground to his left, on the RIGHT side of the frame, from 62 to 92 percent of the width. The mug stands on the ground at 14 percent.""", """HIS POSE
- Sitting cross-legged on the ground like a coach at the side of a hall, back relaxed, body turned toward the right side of the frame, black joggers, off-white high-top sneakers.
- LEFT SIDE OF THE FRAME: his right elbow rests on his right knee and his chin rests on that loose fist, knuckles under the chin, four fingers curled, thumb along the index finger.
- RIGHT SIDE OF THE FRAME: his left forearm lies across his other thigh, the hand hangs relaxed toward the chessboard, four fingers and one thumb, index finger just above one white knight.
- The black headphones rest round his neck.""", "HIS EXPRESSION\n- Watching something to the right with a quiet proud half smile, eyes warm, brows relaxed.", """THE CHESSBOARD
- Wooden, eight by eight squares, brown and cream, a game in progress after about ten moves: some pawns advanced in the middle, both sides still have a king and a queen, a few captured pawns lie beside the board. No letters or numbers.""", NIGHT, NOT + " No glasses changes, no beard."]), 1)
def run(n): refs, prompt, cut = SHOTS[n]; os.makedirs(F, exist_ok=True); miss = [r for r in refs if not os.path.exists(r)]; assert not miss, miss; return gen.call(refs, prompt, F + n + ".png", cutout=bool(cut))
if __name__ == "__main__":
    if len(sys.argv) > 2: [run(n) for n in sys.argv[2:]]
    else: [print(f"\n{'=' * 30} {n} ({len(q.split())} words)\n{q}") for n, (_, q, _) in SHOTS.items()]
