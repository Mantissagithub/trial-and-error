"""prompt bible. every shot = STYLE + who is in it + room + a full shot spec + NEVER. no vague verbs, say where every hand is."""

STYLE = """RENDERING STYLE
- Hand-drawn 2D anime feature film key frame, not 3D, not photoreal, not painterly.
- Line: black ink contours with real thick-to-thin variation. Heaviest on the outer silhouette, medium on major folds and muscle edges, hairline on small details.
- Colour: flat cel shading with exactly three values per material: base, one hard-edged shadow shape, one small highlight shape. No airbrushed gradients on skin or cloth.
- Halftone: fine round dots only inside shadow shapes, never on lit skin and never over the eyes.
- Edges: a very thin red offset on the left outer contour and cyan offset on the right outer contour of characters, about 2 pixels wide.
- Finish: crisp at full resolution, clean corners, no smudges, no scratchy noise."""

HIM = """THE YOUNG MAN (copy the attached model sheet exactly)
- Face: early twenties, straight nose, defined jaw, thick straight black eyebrows, dark brown eyes with one round white catchlight, same skin tone as the sheet.
- Moustache: full, black, neat, slightly turned down at the ends, a small gap under the nose. No beard.
- Glasses: black rectangular full-rim frames sitting straight on the nose, thin temples going over the ears, clear lenses with the eyes fully visible.
- Hair: voluminous black hair swept up and to his left in thick separate locks, sides faded short above the ears.
- Clothes: charcoal pullover hoodie, hood down, two plain drawstrings with dark metal tips, ribbed cuffs. Black over-ear headphones resting round his neck.
- Build: strong and solid, broad shoulders, thick neck, athletic."""

HIS_ARMS = """HIS FOREARMS AND HANDS (the most important part of this drawing)
- Sleeves are pushed up and bunched just below the elbows, so both forearms are bare from elbow to wrist.
- Forearm shape: clearly muscular like a rock climber. Widest a third of the way down from the elbow, then a strong taper into a thick, bony wrist. The outer contour bulges outward over the
  brachioradialis on the thumb side and curves separately over the flexor mass on the little finger side. The two contours are never parallel, never a tube.
- Inner drawing: one long tapered shadow shape separating brachioradialis from the extensors, a second smaller one along the ulna, two raised veins crossing the forearm diagonally and one
  forking on the back of the hand, a visible wrist bone bump on the little finger side.
- Hands: large, broad and masculine, palm nearly as wide as it is long. Exactly four fingers plus one thumb per hand. The middle finger is longest, index and ring slightly shorter, little finger
  reaches the last joint of the ring finger. Every finger has two visible knuckle joints with short crease lines and a short square nail.
- Knuckles: four distinct bumps in a gentle arc, tendons running from them toward the wrist, small hard-edged shadows between them.
- Each hand joins its own wrist and its own forearm in an anatomically possible direction."""

ROKU = """ROKU, THE SMALL ROBOT (copy the attached model sheet exactly)
- Body: one boxy dark warm-grey graphics card, chamfered corners, four corner screws, a gold ridged connector comb across the top, thin yellow diagonal stripes at the top left and bottom right corners.
- Face: one large round fan with nine curved dark bronze blades filling most of the front, a flat black hub in its centre, two plain round lime-green glowing eyes on the hub. No mouth, no pupils, no eyebrows.
- Side: one tall glowing lime light strip on its left side, seen on the RIGHT side of the frame. Black heatsink fins behind it.
- Legs: two short jointed grey legs with chunky boots, one yellow band across each toe cap.
- Arms: exactly two. Each has one rigid upper arm segment, one round mechanical elbow, one rigid forearm segment, one wide yellow-striped cuff, then the fist."""

ROKU_FIST = """ROKU'S FISTS
- The fist continues in a straight line from the forearm, wrist locked straight like a trained boxer. It is about one and a half times as wide as the forearm.
- Exactly four thick square-edged fingers pressed side by side and curled fully into the palm. Seen from the front: four flat rectangular knuckle faces in one straight row, separated by three dark
  vertical gaps. One thumb folded horizontally across the outside of the index and middle fingers.
- Dark grey metal fingers with small worn highlights on the knuckle edges. The only yellow is the cuff behind the fist."""

ROOM = """THE ROOM (copy the attached bedroom plate)
- 3am, raining. Blue-indigo walls. One big two-pane window with a white security grill of vertical bars and small diamonds, dark low skyline and rain behind it.
- Maroon curtain with a white zigzag band, gathered on the left of the window. Cream lampshade on a brass stem, white cylindrical humidifier next to it.
- Desk covered by an indigo cloth with small cream block-print flowers and a striped border. Thick matte black gaming laptop with a slatted side vent. White mug on the right."""

NEVER = """NEVER DRAW: text, letters, numbers, logos, watermarks, panel borders, extra or missing fingers, fused fingers, extra arms or legs, floating hands, tube-shaped arms, a second robot, a second person,
a second window, changed glasses, a beard, blue or grey eyes."""


def shot(*blocks, **spec):
    """spec keys become headed sections, in the order given"""
    return "\n\n".join([STYLE, *blocks, *(f"{k.replace('_', ' ').upper()}\n{v.strip()}" for k, v in spec.items()), NEVER])


PARTNER = shot(HIM, HIS_ARMS, ROKU, ROOM,
    use_of_references="Image 1 is the previous version of this frame: keep its room, lamp, window, laptop, mug, camera height and colours, but replace the arms and the poses completely. "
        "Image 2 is his model sheet. Image 3 is ROKU's model sheet.",
    camera="Lens resting on the desk cloth, looking slightly up, 28mm wide angle, 16:9. The front edge of the cloth runs along the bottom 10 percent of the frame. Everything in focus.",
    composition="His head and shoulders fill the upper left and centre, face at 40 percent from the left and 30 percent from the top. The laptop stands open on the right third, seen from its side, slatted vent "
        "at its left end. ROKU stands at 33 percent from the left, about 40 percent of the frame height tall. Empty cloth is visible around ROKU's boots.",
    his_pose="He leans in over the desk with his chest low and his shoulders wide, weight on his forearms.\n"
        "- LEFT SIDE OF FRAME: his right elbow is planted on the cloth near the left edge. The forearm comes forward toward the camera, foreshortened, and ends in a relaxed but solid fist resting on the cloth at 14 "
        "percent from the left. We see the back of the hand, all four knuckles and the thumb lying along the index finger.\n"
        "- RIGHT SIDE OF FRAME: his left forearm crosses behind ROKU and lies along the desk toward the laptop. His left hand rests flat on the front corner of the laptop base, back of the hand toward us, four fingers "
        "spread slightly and pointing right, thumb hanging over the near edge.\n"
        "- Both hands are completely visible. Nothing covers them.",
    his_expression="Head tilted down toward ROKU, eyes looking directly at it. Left eyebrow raised a little, right corner of the mouth lifted in a quiet, confident smirk, lips closed.",
    roku_pose="Standing on both boots, feet apart, both fists on its hips with elbows out, body leaning back 20 degrees so the fan face and both eyes point up at his face. Proud, tiny, unafraid.",
    light="Warm cream lamp light from the left on his cheek, his right fist and ROKU's left edge. Cold pale blue laptop light from the right on his jaw, left hand and forearm muscles. A soft lime pool on the cloth around ROKU.")

WINDUP = shot(ROKU, ROKU_FIST,
    use_of_references="Image 1 is ROKU's model sheet. Image 2 is the punch that comes a split second AFTER this drawing: same robot, same punching arm on the right side of the frame.",
    output="ROKU alone on a fully transparent background. No room, no ground, no shadow, no speed lines, no glow outside its outline.",
    camera="Straight on, slightly below, 35mm, 16:9. The whole robot is inside the frame with margin on every side, centred, body about 55 percent of the frame height.",
    pose="Frozen in mid-air at the very top of a jump, coiled like a spring, the instant before a straight right punch into the camera.\n"
        "- BODY: the box is rotated 25 degrees so the RIGHT side of the frame is further from us and we see the lime strip and heatsink fins. The fan face still looks at the viewer. The body leans back slightly.\n"
        "- PUNCHING ARM (right side of the frame): the upper arm goes back and slightly down from the shoulder. The round elbow is behind the body, at the far right. The elbow is bent at 90 degrees. The forearm comes "
        "forward, level with the ground, and the fist is loaded next to the right edge of the fan at mid-body height. We look straight at the four flat knuckles.\n"
        "- GUARD ARM (left side of the frame): the elbow points down, the forearm is vertical, and the closed fist is held up in front of the top left corner of the body.\n"
        "- LEGS: the left knee is lifted high in front, the right leg is folded back behind. Both boots are fully visible.",
    expression="Both round eyes are slightly narrowed by a flat dark lid across the top quarter, very bright, locked on the viewer.",
    light="Cool blue rim light along the left edge, lime light from its own strip on the punching forearm, a hard key light from above.")
