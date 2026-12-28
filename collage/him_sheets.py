"""technical reference sheets for modelling him in blender. flat light, no perspective, no coloured rims"""
import os
from concurrent.futures import ThreadPoolExecutor
from gen import call, ROOT
from prompts import HIM
MC = os.path.expanduser("~/Videos/2026-revisit/character/mc/")
OUT = ROOT + "/anim/him/ref/"
LOOK = """RENDERING STYLE
- Clean 2D anime model sheet for a 3D modeller. Black ink contour, flat cel colour: one base, one small hard-edged shadow shape per form, one small highlight. No halftone, no gradients, no coloured rim lines.
- Even frontal studio light, the same in every view. Plain very light warm grey background, no floor shadow.
- True orthographic projection: zero perspective, zero lens distortion, camera exactly level."""
BUILD = """BUILD (lean athletic, a bit muscular, NOT a bodybuilder)
- Shoulders a little broader than the average man, solid neck with visible sternomastoid lines, chest slightly fuller under the hoodie, waist narrower than chest.
- Forearms: toned like a climber. Widest a third of the way down from the elbow, smooth taper into a solid wrist. The thumb side contour bulges softly, the little finger side curves separately, never two parallel lines.
  One soft shadow shape between the muscles, at most one faint vein. No bulging veins, no swollen muscles.
- Hands: natural size for his body, square masculine palm, four fingers and one thumb, clear knuckles, short nails."""
OUTFIT = """LOWER BODY
- Loose black jogger trousers with a few big folds, ribbed ankle cuffs. Off-white chunky high-top sneakers with laces and a thick sole."""
NEVER = """NEVER DRAW: text, letters, numbers, labels, arrows, grid lines, logos, props, a chair, a laptop, panel borders, a beard, extra or missing fingers, fused fingers, tube-shaped arms, bodybuilder arms, hands in pockets,
cropped head or feet, different heights between views, tilted heads, perspective."""
J = lambda *b: "\n\n".join(b)
S = {
"body": ([MC + "MC_REF_nb.png"], J(LOOK, HIM, BUILD, OUTFIT, """LAYOUT
- One row of four full body views of the same man at exactly the same scale, evenly spaced, none touching: 1 front, 2 three-quarter front turned to the viewer's right, 3 exact side profile facing right, 4 back.
- Head top, eyes, shoulders, elbows, wrists, crotch, knees and soles sit on the same horizontal levels in all four views. Each figure is about 90 percent of the image height, whole hair and whole shoes inside the image.
POSE (identical in every view)
- Relaxed A-pose. Standing straight, weight even, feet hip width apart, toes forward. Head level, looking straight ahead, neutral mouth.
- Both arms straight and held 35 degrees away from the body, clear empty gap between arm and torso. Palms face the thighs, fingers straight and slightly apart, thumbs forward.
- In the profile view the near arm hangs straight down beside the body.""", NEVER)),
"head": ([MC + "MC_REF_nb.png", ROOT + "/s01_cold_open/final/4d_smirk.png"], J(LOOK, HIM, """USE OF REFERENCES
- Image 1 is the approved model sheet: match its face, moustache, hair, glasses and skin tone. Image 2 shows how his hair and jaw look close up; ignore its pose and lighting.
LAYOUT
- One row of four heads with necks down to the collarbones, same scale, evenly spaced, none touching, each about 80 percent of the image height: 1 exact front view WITH glasses, 2 exact front view WITHOUT glasses,
  3 exact side profile facing right WITHOUT glasses, 4 exact back view.
- Hair top, eyebrows, eyes, nose base, mouth, chin and ears line up on the same horizontal levels in all four.
- Head perfectly level and symmetrical in the front views, neutral closed mouth, eyes open and looking straight at the viewer, both ears visible.
- No hoodie and no headphones here, only a plain bare neck.
- The profile clearly shows the forehead slope, nose bridge, lips, chin projection, jaw angle, ear placement and how far the hair sweeps forward past the forehead.""", NEVER)),
"arms": ([ROOT + "/anim/him/ref/body.png", MC + "MC_REF_nb.png"], J(LOOK, """SUBJECT
- Only the right forearm and hand of the young man in the attached images, same skin tone, cut off cleanly by the bunched charcoal hoodie sleeve just below the elbow.""", BUILD, """LAYOUT
- Six separate drawings in two rows of three, same scale, evenly spaced, none touching, every one pointing straight down with the sleeve at the top.
- TOP ROW, relaxed open hand, fingers straight and slightly apart: 1 back of the hand facing us, 2 thumb side facing us, 3 palm facing us.
- BOTTOM ROW, closed fist, wrist straight, thumb folded across the outside of index and middle fingers: 4 back of the hand facing us, 5 thumb side facing us, 6 palm side facing us with the curled fingers visible.""", NEVER)),
}
go = lambda k: call(S[k][0], S[k][1], f"{OUT}{k}.png")
if __name__ == "__main__":
    with ThreadPoolExecutor(2) as p: list(p.map(go, ("body", "head")))
    go("arms")
