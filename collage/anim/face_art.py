# face pieces for the reaction. only the face area of these gets used, arms always come from the plate
import concurrent.futures as cf, sys
sys.path.insert(0, "..")
import prompts as p
from gen import ROOT, call
T = f"{ROOT}/anim/tex"
def ed(change): return (f"{p.STYLE}\n\n{p.HIM}\n\nTHIS IS AN EDIT OF IMAGE 1. Everything stays identical in position, size, line and colour: camera, crop, head position and angle, hair, ear, glasses frame, nose, "
    f"moustache, jaw, headphones, hoodie, both arms, hands, room, laptop.\n\nCHANGE ONLY HIS FACE\n{change}\n\n{p.NEVER}")
J = [("face_blank", "- Both eyes: remove the brown irises, pupils and catchlights completely. The eye openings keep exactly the same shape, lids, lashes and size, filled with clean plain off-white eyeball and the "
      "same soft shadow under the upper lid.\n- Brows and mouth stay exactly as they are."),
     ("face_flinch", "- He flinches at a loud bang right in front of him: both eyes squeezed tightly shut into short curved downward lines with two tiny crease lines at the outer corners.\n- Eyebrows pulled down and together, one "
      "crease between them.\n- Mouth: teeth clenched in a small tight grimace, corners pulled back. No open mouth."),
     ("face_half", "- Upper eyelids lowered halfway, relaxed, mid blink. Lower half of the brown irises visible, looking down.\n- Eyebrows at their normal relaxed height, not raised.\n- Lips closed, neutral."),
     ("face_wow", "- Impressed: eyes wide, irises fully visible with a gap of white above, looking down at the desk in front of him.\n- Eyebrows raised very high.\n- Mouth open in a small round 'oh', dark inside, no teeth.")]
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda j: call([f"{T}/plate_surprised.png"], ed(j[1]), f"{T}/{j[0]}.png"), J))
