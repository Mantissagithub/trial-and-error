"""the wall clock for the room shot. hands are left off, co/scene.py draws them so they can tick"""
from gen import call, ROOT
from prompts import STYLE
call([ROOT + "/s01_cold_open/final/3b_lamp_on.png"], STYLE + """

SUBJECT
- One small, cheap, plain round wall clock, the kind found in an ordinary Indian home, seen perfectly straight on, centred, filling about 80 percent of the image height.
- Rim: a simple slim dark charcoal plastic ring, one hard-edged shadow shape along its lower right inside edge, one small highlight arc at the upper left.
- Face: flat pale cream disc, a thin shadow crescent cast by the rim along the upper left inside edge.
- Marks: twelve short thick dark strokes, one per hour, evenly spaced and pointing at the centre. The strokes at 12, 3, 6 and 9 are a little longer. Nothing else on the face.
- Centre: a small dark round pin exactly in the middle.
USE OF REFERENCE
- The attached room is only for line weight and drawing style, so the clock looks drawn by the same hand. Draw no part of the room.
LIGHT
- Even neutral light. The night colour is added later.
OUTPUT
- The clock alone on a fully transparent background. No wall, no drop shadow, no glow.
NEVER DRAW: clock hands, numbers, letters, a brand name, a logo, a pendulum, a second clock, perspective, an oval shape, coloured rim lines.""", ROOT + "/s01_cold_open/final/3_clock.png", cutout=True)
