"""the title card, three drawn mockups. blue lock is explained as a feeling and a design language, nothing of it is copied. python3 title_gen.py NAME.."""
import sys
import gen, prompts as p
from s02_morning import MC, F1
O = f"{gen.ROOT}/title_gen/"
THEME = """THE ANIME THIS TITLE CARD MUST FEEL LIKE
- Blue Lock is a Japanese football anime. Three hundred young strikers are locked into a cold, windowless, high-tech facility and only one of them will come out as the best in the world. Everybody else is eliminated. It is closer to a survival thriller than to a sports story.
- Its one idea is EGO: you become great by devouring your own failures. A player loses, is torn apart, understands exactly why he lost, and in that second something wakes up in him. Failure is the fuel. That is why the title here is TRIAL AND ERROR.
- How the awakening looks: the world drops to near black, the face falls into hard shadow, the eyes ignite and leave burning trails, and a huge living aura rises, half flame and half ink, with sharp torn tongues. Space itself cracks like glass. The hero looks dangerous, hungry and completely calm.
- Its design language: near-black blues and one violent accent colour, extreme low or close cameras, hard diagonals, heavy ink blacks, razor-thin highlights, broken glass and splinters, tight type that looks cut with a blade.
- Take over this FEELING and this level of drawing. Do not draw any character, uniform, emblem, logo or ball from that show. Everything here is original."""
LETTER = """THE LETTERING (the most important thing in the picture)
- It reads exactly: TRIAL AND ERROR. Capital letters, English, spelled T-R-I-A-L, A-N-D, E-R-R-O-R. Every letter complete and readable in half a second on a phone. Written once.
- Hand-drawn by an anime title designer, one connected custom logo, NOT a font: very heavy, tight, forward-leaning letters with sharp blade-like ends. Some strokes shoot out far beyond the word as long spikes. Neighbouring letters lock into each other with narrow even gaps.
- Hierarchy: ERROR is by far the biggest word, TRIAL is clearly smaller above it, AND is small and wedged between them.
- Surface: bone white faces, a thick black ink edge, a deep solid side in near-black indigo, thin lime light on the edges. Fine scratches and dry ink texture inside the white, never so much that a letter gets lost.
- ERROR is damaged: one clean diagonal crack runs through the word, the two halves are shifted a little against each other, lime light burns out of the crack, small sharp splinters fly off. It is broken and still standing."""
COLOUR = "COLOUR\n- Near-black indigo and pure ink black fill most of the picture. Bone white lettering. One accent only: electric lime #B9F91A for fire, eyes, cracks. A little cold steel blue in the shadows. His skin keeps its natural warmth, deep in shadow. No orange, no pink, no purple, no rainbow."
FRAME = "FRAME\n- 16:9 film frame. All lettering stays inside the middle 88 percent of the width and between 12 and 88 percent of the height, nothing important at the edges."
NO = "NEVER DRAW: any other text, Japanese characters, small print, signatures, watermarks, logos, misspelled or repeated or missing letters, a football, a uniform, a known anime character, a second person, extra fingers, comic speech bubbles, stickers, cheerful cartoon style, a plain computer font, panel borders, black bars."
def pic(refs, use, *b): return refs, "\n\n".join(["ANIME TITLE CARD, a finished key visual for the opening of an original anime film.", THEME, p.STYLE, LETTER, *b, COLOUR, "USE OF REFERENCES\n" + use, FRAME, NO])
SHOTS = {
"ego": pic([MC, F1 + "4d_smirk.png"], "- Image 1 is his model sheet: copy face, hair, glasses, moustache and hoodie exactly. Image 2 shows the same man in the finished film: match its line quality and face drawing. Do not take its room, colours or pose.", p.HIM, """PICTURE: THE AWAKENING
- Extreme close-up of his face, slightly from below, tilted a few degrees, filling the upper 65 percent of the frame. Chin lowered, he looks straight into us from under his brows. Calm, starving, a very small one-sided smile.
- Three quarters of the face lie in solid ink black shadow. Only the glasses, the eyes, the edge of the nose and one cheekbone are cut out by hard light. Both eyes are clearly visible through the lenses, the irises burn lime, and from the outer corner of the eye on the right a long lime trail of light whips out of the frame.
- Behind him the aura: enormous torn tongues of black ink and lime fire rising up and to the right, drawn as flat hard-edged shapes with ink lines, not as soft glow. His hair lifts in it.
- The lettering cuts across the lower part of the picture in front of him, rising from lower left to upper right, about 85 percent of the frame width. It covers his chin and collar but never his eyes, nose or moustache."""),
"wall": pic([MC, F1 + "5c_punch.png"], "- Image 1 is his model sheet: use the view from behind for hair, hoodie, trousers and shoes. Image 2 is ROKU, his small robot: copy its boxy graphics card body, gold comb, round fan and lime side light.", p.HIM, """PICTURE: THE THING HE HAS TO BEAT
- Very low camera near the ground, 20mm wide angle. A black, empty, endless hall with a wet mirror floor.
- The lettering is a real, gigantic structure in this hall, as tall as a building, cut out of white steel, standing in deep perspective and leaning over the viewer. It fills the upper 70 percent of the frame, close to straight on, so every letter reads at once.
- In front of it, small, in the middle of the lower third, he stands with his back to us, feet apart, fists loosely closed, head raised to the letters, hoodie and hair pulled sideways by the wind. About 26 percent of the frame height, a sharp black silhouette with a thin lime rim. ROKU stands on the ground right beside his leg, no higher than his knee, the same stance.
- From his body his aura rises: black and lime flames as flat torn shapes, climbing up toward the crack in ERROR, as if he had just hit it. Shattered splinters of the letters hang in the air and are mirrored in the floor.
- They stand in front of the gap below the letters, they hide no part of any letter."""),
"logo": pic([F1 + "5d_burst.png"], "- Image 1 is the film frame directly before this one, a punch: only for the energy, the ink lines and the exact lime. Do not draw the robot, the fist or the bright background.", """PICTURE: ONLY THE TITLE, one second after the punch
- No person, no robot, no place. The lettering alone, huge, about 84 percent of the frame width and 62 percent of the height, on ink black, slightly tilted upward to the right, seen a little from below so the deep sides of the letters show.
- Behind the letters the black space itself is broken like a thick pane of glass: long sharp cracks run from the centre of ERROR to all edges, big dark glass plates are pushed out toward us at different angles, each with a razor-thin steel blue edge.
- Out of the crack in ERROR climbs a living flame of lime and black ink, flat hard-edged torn tongues, high on the right side, lower on the left. It licks behind and around the letters, never in front of them.
- One of the letters gets a clever detail that belongs to the idea: the O of ERROR is an eye that has just opened, a narrow burning lime iris with a black pupil inside the bone white ring. It still reads as an O.
- Strong empty black around the logo so it stands alone.""")}
if __name__ == "__main__":
    for n in sys.argv[1:]: r, t = SHOTS[n]; gen.call(r, t, O + n + ".png", 0)
