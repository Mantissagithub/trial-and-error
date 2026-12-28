"""scene 2, morning: read, stare at the wall, get it, write it down.
python3 s02_morning.py                 prints every prompt, spends nothing
python3 s02_morning.py draft NAME..    small cheap draft to check pose and layout
python3 s02_morning.py final NAME..    the locked setting, only after the draft is right"""
import os, sys
import gen, prompts as p
from gen import ROOT
V = os.path.expanduser("~/Videos/2026-revisit"); MC, RK = V + "/character/mc/MC_REF_nb.png", V + "/character/roku/ROKU_LOCKED_m2_chibi.png"
LAP = V + "/set/laptop_views/"; F1, D, F = f"{ROOT}/s01_cold_open/final/", f"{ROOT}/s02_morning/draft/", f"{ROOT}/s02_morning/final/"; REV = V + "/set/plate_D_reverse.png"

# the user's own habits, one place to change them
READS = "two stapled A4 sheets of a printed research paper, seen as white paper with grey lines and one small grey diagram, no readable letters"
DRINK = "the plain white mug, with a thin curl of steam"

MORNING = """LIGHT, EARLY MORNING JUST AFTER SUNRISE
- Key light: warm golden sunlight (soft amber, like 255 214 150) coming in through the big grilled window. It is low and slanted, so the window grille throws long clean diagonal bar and diamond shadows.
- Fill light: soft pale blue from the walls. Shadows are blue-violet, never black and never brown.
- The lamp is OFF. The laptop screen is not a light source. The rain is over, the sky is clean pale peach near the skyline turning light blue above.
- Mood: quiet, fresh, still. Brighter and warmer than the night scene, same line work and same cel shading."""

HEADPHONES_ON = """HEADPHONES (different from the model sheet: he is WEARING them now)
- Black over-ear headphones worn properly. The band goes over the top of his head, pressing a shallow dent into the hair, hair locks stick out in front of and behind the band.
- One large round ear cup covers each ear completely. No ear is visible. The glasses temples disappear under the cups.
- There is only one pair of headphones. Nothing hangs around his neck."""

# he wears them in this scene, so the model sheet line about the neck has to go or the two fight
HIM = p.HIM.replace(" Black over-ear headphones resting round his neck.", " Nothing round his neck."); assert HIM != p.HIM

HAIR = """HIS HAIR UNDER THE HEADPHONES
- Same hair as in the approved close shot: thick, voluminous, made of many separate glossy curved wavy locks swept up, forward and to his left, uneven spiky outline, short faded sides. Not flat, not straight, not fine brushed strands, not combed down.
- The band sinks between the locks. In front of the band the hair stays high and full."""
HEADPHONES_ON += "\n\n" + HAIR

LAPTOP = """HIS LAPTOP (copy the attached laptop sheet exactly, it is a big heavy 16 inch gaming laptop, not a thin office laptop)
- Colour and material: matte black-charcoal everywhere. No silver, no aluminium, no rounded soft corners.
- Base: thick, about one tenth as high as it is deep, with cut-off angled front corners and a bevelled edge. Small rubber feet lift it slightly.
- Side of the base, from the hinge toward him: ten slanted parallel black vent slots, then one rectangular USB port, one small oval port, one round audio jack.
- Rear edge: two wide slanted vent grilles, one at each corner, with a plain solid strip between them.
- Hinge: two separate short blocky hinges, one near each end. The lid sits slightly in front of the rear edge, so a ledge of the base sticks out behind it.
- Lid: thin flat slab with cut-off top corners, opened to about 110 degrees. Its back has one lighter angled facet along the left and right edges and one small plain diamond in the centre. No logo, no letters.
- Screen side: thin even black bezel, a tiny webcam dot in the middle of the top edge.
- Keyboard: full size with a separate number pad on the right, black keys, each key outlined by thin white backlight. Large plain trackpad below, slightly left of centre.
- The base lies perfectly flat on the desk. Lid and base share the same width and the same perspective."""

SOFT_ARMS = """HIS FOREARMS AND HANDS
- Sleeves pushed up and bunched just below the elbows. Forearms athletic and toned like the approved close shots: widest a third of the way down from the elbow, tapering into a solid wrist, one long soft shadow shape
  between the muscles, at most two faint veins. Never a tube.
- Each visible hand has exactly four fingers and one thumb, two knuckle joints with short crease lines per finger, short square nails, and joins its own wrist in a possible direction."""

ROKU_CALM = """ROKU'S LIMBS IN THIS SHOT
- Exactly two arms and two legs. Each arm: one upper arm, one round elbow, one forearm, one wide yellow-striped cuff, one small closed fist with four blocky fingers and a thumb.
- The fists are square dark GREY METAL blocks. Never skin colour, never human hands, no fingernails, no gloves.
- Each leg: short, jointed, ending in one chunky boot with a yellow toe band. The legs are grey metal cylinders with a visible round knee joint. Never trousers, never laced shoes."""

ONLY = lambda what: f"OUTPUT\n- {what} alone on a fully transparent background. No room, no wall, no floor, no cast shadow, no glow outside the outline, no speed lines."
KEEP = lambda rest: f"THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line and colour: {rest}. Do not redraw, move, crop or rescale anything else."
def edit(change, keep, *blocks): return "\n\n".join([p.STYLE, *blocks, KEEP(keep), "CHANGE\n" + change, p.NEVER])

STARE_KEEP = "his head angle, hair, headphones, glasses frame, moustache, shoulders, hoodie, arm, hand, the paper, all of ROKU, every outline and the transparent background"
SHOTS = {
# ---- places
"room": ([F1 + "3b_lamp_on.png", LAP + "lap_front34.png", LAP + "lap_top.png"], edit("""- The time of day only. Night becomes early morning, as described under LIGHT.
- Outside the window: the same skyline and trees, now in soft morning haze under a pale peach and light blue sky. No rain, no wet streaks.
- The lamp is switched off, its shade plain cream without any glow.
- The laptop is replaced by his real one from images 2 and 3, seen straight from the front in the same spot in the middle of the desk: a little wider and clearly thicker than the old one, matte black, white-lit key outlines, screen dark and dull. No cyan light on the cloth, the floor or the wall.
- Long slanted golden light patches with grille shadows lie across the desk cloth, the floor tiles and the rug, falling toward the lower right.
- The blank strip of wall between the window and the right corner stays completely empty.""", "camera, crop, every piece of furniture, curtain, window frame and grille, bed, pillow, phone and cable, shelf and its contents, whiteboard, router, monitor, chair, backpack, rug, humidifier, mug", MORNING, LAPTOP), 0),
"wall": ([REV, F1 + "3b_lamp_on.png"], "\n\n".join([p.STYLE, MORNING, """USE OF REFERENCES
- Image 1 is this exact side of his room. Copy its layout: white door on the left, plain blue wall in the middle, tall wardrobe on the right. Image 2 only shows the finished film's line work.
CAMERA
- Eye level, perfectly straight on, no tilt, 35mm, 16:9. We are closer than in image 1. The empty blue wall is the subject.
COMPOSITION
- The bare wall fills the frame from 14 percent to 86 percent of the width and from the top edge down to 88 percent of the height.
- LEFT 14 PERCENT: only the right edge of the white door frame with the door handle, and the small two-switch plate right beside it.
- RIGHT 14 PERCENT: only the left edge of the wardrobe with its dark wooden frame.
- BOTTOM 12 PERCENT: grey skirting board and a strip of cream floor tiles.
- The wall itself is completely bare: no pictures, no nails, no cracks, no writing. Flat blue with very subtle paint texture.
LIGHT ON THE WALL
- One large slanted patch of golden window light with grille bars and two diamonds lies across the left third of the wall. The middle and right of the wall are calm even blue.
- No chair, no bed, no person, no robot."""," ".join([p.NEVER, "Also never draw a clock, a poster or a whiteboard."])]), 0),
# ---- him
"headphones": ([MC, F1 + "4d_smirk.png"], p.shot(HIM, HEADPHONES_ON, SOFT_ARMS,
    use_of_references="Image 1 is his model sheet. Image 2 is the finished look of his face, hair and hands up close. Ignore the pose, light and room of image 2.",
    output="Him alone, chest up, on a fully transparent background. No room, no shadow, no glow outside the outline.",
    camera="Close-up, eye level, 50mm, three-quarter view: his face is turned 30 degrees toward the right side of the frame. 16:9.",
    composition="Head centred at 48 percent from the left. Top of the hair 6 percent below the top edge. The frame cuts him at mid chest. Both elbows are inside the frame.",
    his_pose="The exact moment the headphones settle on his ears.\n- Both arms are raised, elbows out and pointing down and outward at about 45 degrees.\n"
        "- LEFT SIDE OF FRAME: his right hand holds the near ear cup from outside. The palm covers the cup, four fingers wrap over its top and back edge pointing up and slightly back, the thumb is below the cup along the jaw.\n"
        "- RIGHT SIDE OF FRAME: his left hand holds the far ear cup the same way. We see mostly the backs of four fingers and the knuckles, the thumb is hidden behind the jaw.\n- Both wrists are straight, both hands complete.",
    his_expression="Eyes just closed, relaxed lids with a clean dark lash line, brows level and soft, lips closed. Calm, shutting the world out.",
    light="Warm golden morning light from the right on his face, right-side fingers and hoodie shoulder. Soft blue-violet shadow on the left side of the head and under the jaw."), 1),
"stare": ([MC, RK, F1 + "4d_smirk.png"], p.shot(HIM, HEADPHONES_ON, SOFT_ARMS, p.ROKU, ROKU_CALM,
    use_of_references="Image 1 is his model sheet. Image 2 is ROKU's model sheet. Image 3 is the finished look of both up close and the true size of ROKU next to him: ROKU is about as tall as his head. Ignore its pose, light and room.",
    output="Him and ROKU only, on a fully transparent background. No chair, no room, no shadow behind them, no glow outside the outline.",
    camera="We ARE the wall he is staring at. Perfectly frontal, eye level, 50mm, medium shot, 16:9, no tilt, almost symmetrical like a passport photo. That stiffness is the joke.",
    composition="His face is centred at 50 percent from the left, eyes on the line 38 percent from the top, top of the hair 5 percent below the top edge. Shoulders are level. The frame cuts him at the stomach.",
    his_pose="Sitting upright and completely still, shoulders relaxed, head straight.\n"
        f"- LEFT SIDE OF FRAME: his right forearm comes up from the bottom edge and his right hand holds {READS}. He holds them by the lower corner at chest height, thumb in front, four fingers behind, the sheets drooping a "
        "little to the side, forgotten.\n- RIGHT SIDE OF FRAME: his left arm hangs down naturally, the hand is below the frame and not visible.",
    his_expression="Total blank stare straight into the lens. Both eyes open and exactly level, irises centred, upper lids a little heavy, brows completely flat, horizontal and relaxed with a clear gap above the glasses, no frown lines, mouth a straight closed line. Not angry, not determined, not sad. Blank, like a buffering video. Thinking so hard that nothing shows.",
    roku_pose="Sitting on his left shoulder, on the RIGHT side of the frame, facing exactly the same way as him, straight into the lens.\n- Its box body is upright beside his headphones without touching his face. Both short legs hang down in "
        "front over the hoodie, boots together. Both fists rest on its own knees.\n- Both lime eyes are plain round circles, wide open, staring at us just as blankly.",
    light="They face away from the window, so golden morning light comes from behind: a warm thin rim on the hair, headphones, both shoulders and ROKU's top comb. The faces are in soft clear blue-violet bounce light, fully readable."), 1),
"stare_spark": ([F + "stare.png"], edit("""- His eyes: open wider by about a quarter, brows lifted and slightly rounded, pupils a little smaller.
- A tiny four-pointed lime-green spark is reflected in the upper right of BOTH glasses lenses, same place in each.
- His lips part very slightly.""", STARE_KEEP), 1),
"stare_smile": ([F + "stare.png"], edit("""- He got it. A small quiet closed-mouth smile, the corner on the right side of the frame a little higher, a tiny crease in that cheek.
- Eyes bright and focused into the lens, lower lids slightly raised, brows relaxed and a touch lifted.
- Very soft lime-green light from the front touches his cheekbones, the front of the glasses frame and the front of ROKU's body.""", STARE_KEEP), 1),
"write": ([MC, F1 + "4d_smirk.png", RK, LAP + "lap_rear34.png", LAP + "lap_top.png", REV], p.shot(HIM, HEADPHONES_ON, SOFT_ARMS, LAPTOP, p.ROKU, ROKU_CALM, MORNING,
    use_of_references="Image 1 is his model sheet. Image 2 is the finished look of his face, forearms, hands and the desk cloth. Image 3 is ROKU. Image 4 is his laptop from EXACTLY the angle needed here. Image 5 is the same laptop from above, for the "
        "keyboard. Image 6 is the side of the room behind him.",
    camera="We stand behind the desk near the window and look back at him past the laptop. 35mm, 16:9, no tilt, camera slightly above the height of the keyboard.",
    composition="He is at 38 percent from the left, chest up, top of the hair 6 percent below the top edge, his body and face in three-quarter view turned toward the right side of the frame. The laptop stands on the right half of the desk in the "
        "same three-quarter rear view as image 4: the hinge and the back of the lid toward us and to the right, the open keyboard side toward him on the left. The lid spans 52 to 86 percent of the width and its top edge is at 40 percent from the top, so it "
        "never covers his face. ROKU is at 13 percent from the left in front. The indigo block-print cloth fills the bottom 18 percent.",
    his_pose="Leaning in a little, typing on the keyboard of THIS laptop.\n- His right forearm, the one nearer to us, comes from the lower left and lies on the cloth in front of his chest. The wrist is level with the keyboard. His right hand rests on the keys "
        "just left of the lid edge: back of the hand up, four fingers curved down onto separate keys, thumb hovering over the space bar. This hand is complete and clearly visible.\n- His left forearm is behind it and further away. His left hand is on the far "
        "side of the keyboard, only the wrist and knuckles show, the finger tips are hidden behind the edge of the lid.\n- Fingers touch the keys. They do not touch the screen, do not sink into the base and do not float above it.",
    his_expression="Completely focused, eyes looking at the screen, which is on the right, brows slightly drawn together, the smallest hint of a smile. Moustache full and thick as on the model sheet.",
    roku_pose="Sitting on the cloth, seen from three-quarter behind its lime strip side, legs stretched forward, leaning back on both fists, fan face tilted up toward his face, watching him.",
    objects=f"At 93 percent from the left on the cloth stands {DRINK}. Behind him, slightly simplified and quiet: plain blue wall, the white door at the left edge, the wardrobe at the right edge.",
    screen_light="We cannot see the screen itself. It throws a soft pale blue light on his chin, glasses and the visible fingers."), 0),
"write_b": ([F + "write.png"], edit("""- Only the four fingers and thumb of his near hand move, as in the next frame of typing: index and ring finger are lifted about one centimetre above the keys, middle and little finger press down, the thumb taps the space bar.
- Wrist, palm and forearm stay exactly where they are.""", "his face, hair, headphones, glasses, hoodie, forearms, wrists, laptop, ROKU, mug, cloth, room, light and shadows"), 0),
"roku_sit": ([RK, F1 + "4d_smirk.png"], p.shot(p.ROKU, ROKU_CALM,
    use_of_references="Image 1 is ROKU's model sheet. Image 2 is the finished look of ROKU in the film.",
    output="ROKU alone on a fully transparent background. No stack, no ground, no shadow, no glow outside its outline.",
    camera="Straight on, very slightly from below, 50mm, 16:9.",
    composition="ROKU is centred and fills 78 percent of the frame height, with clear margin on every side.",
    roku_pose="Sitting on the edge of something flat that is not drawn. The bottom of its box body is level. Both legs hang down over the edge, bent at the knee, boots side by side and slightly swinging to the left.\n"
        "- Its arm on the left side of the frame rests on its knee, fist closed. Its arm on the right side is raised in a small proud fist beside its body, elbow bent at 90 degrees, wrist straight, knuckles up.",
    light="Warm late golden light from the left, soft blue-violet shadow on the right side, its own lime strip lit."), 1),
}
# ---- the seven ideas: lime chalk on black, four to a sheet, so eight pictures cost two drawings. code draws them on, moves them and lights the wall
CHALK = """RENDERING STYLE
- Glowing chalk line drawings: bright yellow-green lime lines (190 250 10) on a completely flat pure black background (0 0 0). Nothing else has colour except small accents of white at the brightest points.
- Confident hand-drawn lines, thick to thin, slightly dusty chalk edges, open shapes with a little sparse hatching. No filled grey areas, no gradients, no panel frames.
- The little robot is always the same simple chalk version of ROKU from image 1: square box body, comb on top, one big round fan, a round hub with two round eyes, two short arms with block fists, two short legs with boots.
LAYOUT
- The image is divided into four equal quarters, two on top and two below. One separate drawing in the middle of each quarter. Every drawing stays inside its own quarter with at least 7 percent empty black around it. Nothing crosses the middle lines. No divider lines are drawn."""
NOPE = "NEVER DRAW: text, letters, numbers, labels, equations, logos, frames, grid lines between the quarters, any colour except lime and white, a human, extra robot limbs."
SHOTS["ideas_a"] = ([RK], "\n\n".join([CHALK, """THE FOUR DRAWINGS
- TOP LEFT, one stream becomes many: ROKU stands at the left end with one fist forward. One thick beam of light leaves the fist, then splits into four separate flowing ribbons that weave over and under each other like a loose braid and continue to the right edge of the drawing.
- TOP RIGHT, wild streams held in balance: on the left four ribbons whip about wildly in tangled loops. In the middle they pass through a tall flat diamond-shaped lattice gate. On the right they come out as four perfectly straight, evenly spaced parallel lines. ROKU stands under the gate and holds it up with both fists.
- BOTTOM LEFT, two lanterns: one landscape line with three mountain peaks, the middle one tallest. On the left a big hanging lantern throws a wide soft cone that covers all three peaks. On the right a small lantern throws one narrow bright beam that hits only the top of the tallest peak. ROKU is tiny, standing between the two lanterns, looking from one to the other.
- BOTTOM RIGHT, only the hit counts: ROKU holds a drawn bow at the left. About twenty thin faint arrows lie broken and scattered on the ground and stuck around the edge of a large round target at the right. Exactly one thick, very bright arrow stands in the exact centre with a burst of short rays.""", NOPE]), 0)
SHOTS["ideas_b"] = ([RK], "\n\n".join([CHALK, """THE FOUR DRAWINGS
- TOP LEFT, the forge: a huge press with a heavy flat hammer comes down on a big rough block. Out of the other side comes a neat row of six small perfect cubes. Sparks fly. ROKU pulls the big lever on the left with both hands.
- TOP RIGHT, the trust ring: ROKU sprints to the right, leaning forward, one boot off the ground. A large glowing circle on the ground is drawn around the place it started from. Its front fist has just touched the inside edge of the ring, and the ring bends outward slightly and flares there, holding it back.
- BOTTOM LEFT, the glass gate: a tall thin rectangular gate of glass stands in the middle. ROKU walks through it from left to right, half of it already through, looking exactly the same on both sides. A trail of small boot prints leads up to the gate, and each print floats up from the ground into a neat vertical column of small marks beside the gate.
- BOTTOM RIGHT, the click: one large light bulb shape made of the four braided ribbons, very bright, with short rays all around. ROKU sits on top of it with both fists raised.""", NOPE]), 0)

# ---- reading at the table, page after page
PAPER_LOOK = "White A4 printer paper with thin grey text lines and one small grey figure per page, no readable letters. Pages are thin, slightly curved, with one hard shadow under the lifted edge."
READ_KEEP = "camera, crop, room, door, wardrobe, wall, window light, his head size and position, hair, headphones, glasses, moustache, hoodie, shoulders, ROKU's design, the mug, the block-print cloth"
SHOTS["read_a"] = ([F + "write.png", MC, F1 + "4d_smirk.png"], edit(f"""- The laptop is gone completely. Where it stood we see the indigo block-print cloth and the lower part of the wardrobe behind it.
- On the cloth directly in front of his chest lies an open pile of printed papers, seen from the far side of the desk, so the pages are upside down for us. {PAPER_LOOK} The pile is about 30 sheets high and a little untidy.
- On the right half of the desk lies a second, face-down pile of about 15 finished sheets.
- HIS LEFT SIDE OF THE FRAME ARM (his right arm, nearer to us): the forearm lies on the cloth, the hand rests flat on the open page and holds the pile still, four fingers together, thumb apart.
- HIS OTHER ARM (his left, on the right side of the frame): the forearm is on the cloth, the hand holds the far right corner of the top page between thumb and index finger, about to turn it. The other three fingers are softly curled.
- Both hands are complete: exactly four fingers and one thumb each, natural size, connected to their own wrists.
- His head is tilted down about 20 degrees more and his eyes look down at the page. Calm, absorbed, lips closed. No screen light on his face any more, only warm morning light.
- ROKU has moved closer to the papers at the left: it sits on the cloth beside the pile, leaning forward on both metal fists, both lime eyes looking down at the same page.""", READ_KEEP, HEADPHONES_ON, SOFT_ARMS, p.ROKU, ROKU_CALM, MORNING), 0)
SHOTS["read_b"] = ([F + "read_a.png"], edit("""- The next moment of turning the page. His hand on the RIGHT side of the frame has lifted the top page: the page stands up in a soft curve in the air above the pile, still attached to the pile at its other edge, about half way over.
- That hand still pinches the same corner of the page between thumb and index finger and has moved up and toward the middle with it, elbow slightly raised.
- His eyes follow the turning page. ROKU's head has tilted a little to follow it too.""", "everything else: room, light, his head, hair, headphones, face, hoodie, the other arm and the hand flat on the pile, both piles, mug, cloth, ROKU's place"), 0)
SHOTS["pov_desk"] = ([F1 + "4d_smirk.png", F + "write.png", RK], "\n\n".join([p.STYLE, SOFT_ARMS, p.ROKU, ROKU_CALM, MORNING, """USE OF REFERENCES
- Image 1 shows the finished look of his hands, forearms and the desk cloth. Image 2 shows the same desk in this morning light, the mug and ROKU's size next to him. Image 3 is ROKU's model sheet. Do not draw his face.""", """CAMERA
- His own point of view: straight down onto the desk from above, 90 degrees, no perspective tilt at all, 16:9. The desk fills the whole frame.""", """COMPOSITION
- In the exact centre lies ONE upright sheet of plain white A4 paper on top of a neat thin pile. The sheet is completely BLANK, pure even off-white, a perfect upright rectangle with straight edges parallel to the frame, not rotated. It is 38 percent of the frame width wide and 87 percent of the frame height tall, centred at 50 percent and 50 percent. The edges of a few sheets below peek out by a few millimetres at the right and bottom.
- LEFT SIDE: his left forearm comes in from the bottom left corner, sleeve bunched below the elbow. The left hand lies flat on the left margin of the sheet and holds it down: back of the hand up, four fingers pointing up and slightly right, thumb pointing right. The hand covers at most the left fifth of the sheet, in its lower half.
- RIGHT SIDE: no hand and no arm at all. The right side of the sheet is completely free.
- TOP LEFT CORNER of the frame: ROKU seen from directly above and behind, small, sitting on the cloth, both metal fists on the edge of the paper pile, looking down at it.
- TOP RIGHT CORNER: the white mug seen from above, a round rim with dark coffee, handle to the right, a thin curl of steam.
- Everywhere else: indigo cloth with small cream block-print flowers, slanted golden window light with grille shadows falling across the cloth and softly across the sheet.""", p.NEVER]), 0)
SHOTS["pov_hand"] = ([F1 + "4d_smirk.png", F + "write.png"], "\n\n".join([p.STYLE, SOFT_ARMS, """USE OF REFERENCES
- Images 1 and 2 show the finished look of his hands, forearms, skin tone and hoodie sleeve.""", """SUBJECT
- Only his RIGHT forearm and right hand, seen from straight above as he looks down at a desk. Nothing else.""", """COMPOSITION AND POSE
- The forearm comes in from the bottom right corner of the frame and points up and to the left at about 35 degrees from vertical. The bunched charcoal sleeve is cut by the frame edge.
- The hand is in the middle of the frame, back of the hand up, turned slightly inward. Thumb and index finger pinch something thin and flat that is NOT drawn: the thumb tip is below, the index finger tip above, their tips almost touch, both pointing to the upper left.
- Middle, ring and little finger are softly curled beside the index finger, all three visible, knuckles clear.""", """LIGHT
- Warm morning light from the upper right, soft blue-violet shadow on the lower left side of the arm.""", ONLY("The forearm with its sleeve and the hand"), p.NEVER]), 1)
SHOTS["stare_empty"] = ([F + "stare.png"], edit("""- The sheets of paper and the arm and hand that hold them (left side of the frame) are gone. That arm now simply hangs down at his side like the other one: we see only the shoulder and upper sleeve of the hoodie going down and out of the frame at the bottom, with the same kind of folds as on the other side. No hand is visible.
- The front of the hoodie that was hidden behind the paper is drawn completely, with the same cloth texture and folds.""", "his face, expression, head, hair, headphones, glasses, neck, hood, both drawstrings, the other shoulder and sleeve, all of ROKU, every outline and the transparent background"), 1)

JEALOUS = """ROKU, ALMOST HIDDEN (this is a small joke for people who look twice)
- ROKU is in the TOP RIGHT CORNER only, far away and tiny, peeking out from behind the white mug that stands at the far edge of the desk. The whole visible part of it is smaller than the mug.
- We see only: the upper corner of its dark grey box with a bit of the gold comb, part of the black hub with its two lime eyes, and four dark metal finger blocks curled round the side of the mug. Everything else is hidden behind the mug. No arms, no legs, no fan blades visible.
- Its eyes are narrowed by flat dark lids slanting down toward the middle, a jealous, possessive glare aimed at the papers. It wants his attention back."""
SHOTS["ots_a"] = ([F + "pov_desk.png", F + "headphones.png", F + "room.png", RK, F + "read_a.png"], "\n\n".join([p.STYLE, HIM, HEADPHONES_ON, SOFT_ARMS, JEALOUS, MORNING, """USE OF REFERENCES
- Image 1: the finished look of his hands, the paper, the block-print cloth and the coffee mug in this light. Image 2: his hair, headphones and hoodie up close. Image 3: his desk under the big grilled window in the morning. Image 4: ROKU's model sheet. Image 5: his body, sleeves and reading pose from the front.""", """CAMERA
- Over his RIGHT shoulder. The camera is just behind and above him, looking down and forward onto the desk at about 40 degrees. 35mm, 16:9, no tilt. He is seen from behind, we do not see his eyes or mouth.""", """COMPOSITION
- FOREGROUND LEFT: the back and right side of his head from behind, cut by the left and top edges, filling the left 27 percent of the frame: thick wavy black hair, short faded side, the black headphone band and the round right ear cup, a thin piece of the glasses temple, a sliver of cheek. Below it his right shoulder and the hood fill the bottom left corner. This foreground is dark and calm.
- CENTRE: ONE sheet of white A4 paper lies on a neat thin pile on the desk directly in front of him. Its text side is up and it is upright for him and for us. The sheet is completely BLANK, even off-white. Because of the camera angle it is a clean trapezoid with four straight edges and four clearly visible corners: the bottom edge is a little wider than the top edge. It spans from about 37 to 73 percent of the frame width and from 22 to 90 percent of the height. The edges of a few sheets below peek out slightly.
- TO THE RIGHT of the pile, a second lower pile of finished sheets, face down and blank, partly cut by the right edge of the frame.
- TOP: the far edge of the desk with the lower part of the window and its white grille, soft golden morning haze outside. The white mug stands on the far right corner of the desk at 88 percent from the left and 17 percent from the top.""", """HIS HANDS
- His LEFT hand comes from behind his body on the left and lies flat on the left margin of the sheet, lower half, fingers together, covering at most the left tenth of the sheet.
- His RIGHT forearm comes from the bottom edge of the frame at about 70 percent of the width, sleeve bunched below the elbow. The right hand pinches the BOTTOM RIGHT corner of the top sheet between thumb and index finger, the other three fingers softly curled. It covers only that corner.""", p.NEVER + "\nAlso never draw: a laptop, his face from the front, a big or centred ROKU, text or lines on the papers."]), 0)
SHOTS["ots_b"] = ([F + "ots_a.png"], edit("""- The next moment of turning the page. His right hand, still pinching the same corner of the top sheet, has moved up and to the left. It is now in the air above the middle of the pile, at about 52 percent of the width and 40 percent of the height, wrist bent naturally, forearm crossing the lower right part of the paper.
- The top sheet follows it: it stands up in one soft curve, hinged along its LEFT edge, about half way over. We see its completely blank white back side with one soft shadow.
- Under it the next sheet of the pile is visible on the right side, in exactly the same place and with exactly the same outline as the first one was, also completely BLANK.
- ROKU's eyes have narrowed a little more.""", "camera, crop, his head, hair, headphones, shoulder, left arm and left hand, the pile, the second pile, mug, ROKU's position, desk, cloth, window and light"), 0)

def run(name, final):
    refs, prompt, cut = SHOTS[name]; out = (F if final else D) + name + ".png"; os.makedirs(os.path.dirname(out), exist_ok=True)
    miss = [r for r in refs if not os.path.exists(r)]; assert not miss, f"{name} needs {miss} first"
    return gen.call(refs, prompt, out, cutout=bool(cut)) if final else gen.call(refs, prompt, out, cutout=bool(cut), quality="low")
if __name__ == "__main__":
    if len(sys.argv) > 2: [run(n, sys.argv[1] == "final") for n in sys.argv[2:]]
    else:
        for n, (refs, prompt, cut) in SHOTS.items(): print(f"\n{'=' * 30} {n}  ({len(prompt.split())} words, refs: {', '.join(os.path.basename(r) + ('' if os.path.exists(r) else ' [made earlier]') for r in refs)})\n{prompt}")
