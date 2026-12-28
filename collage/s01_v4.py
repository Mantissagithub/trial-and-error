# poses that hang off the approved arms, plus the punch as its own layer
import concurrent.futures as cf, os, shutil
from PIL import Image
import prompts as p
from bench_effort import V, MC, ROKU
from gen import ROOT, call
O, F = f"{ROOT}/s01_cold_open", f"{ROOT}/s01_cold_open/final"
os.makedirs(F, exist_ok=True)
B, SIDE = f"{F}/4d_smirk.png", f"{V}/set/laptop_views/lap_side.png"
shutil.copy(f"{O}/v3_p4_take1.png", B)
LOCK = """THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, crop, room, window, rain, lamp, humidifier, laptop, mug, cloth, his hair,
glasses, hoodie, headphones, shoulders, BOTH muscular forearms, the fist on the left and the hand on the laptop with all its fingers. Do not redraw or move his arms or hands."""
FACE = ("His face only: the smirk is gone. Both eyebrows are raised high and rounded, eyes a little wider and looking down at {}, lips slightly parted, curious and surprised. "
        "Same head angle, moustache and glasses.")
def edit(change, *blocks): return "\n\n".join([p.STYLE, *blocks, LOCK, "CHANGE\n" + change, p.NEVER])
J = [
    ([B, ROKU, SIDE], edit("- ROKU no longer stands on the cloth. That spot is now empty indigo cloth, his dark hoodie and the desk behind it, with no shadow or green pool left over.\n"
        "- ROKU is still inside the laptop, behind the slatted side vent at the laptop's left end, tiny enough to fit. In the dark gaps between the slats we see only its two round lime eyes, side by side, and "
        "a faint lime glow on the inner edges of the slats.\n- Two small dark metal fists with yellow cuffs hook over the bottom edge of the vent from the inside, four blocky fingers each.\n- "
        + FACE.format("the vent"), p.ROKU), f"{F}/4a_grip.png", False),
    ([B, ROKU, SIDE], edit("- ROKU is no longer standing. It is squeezing out of the slatted side vent at the laptop's left end, about half its standing size, body tilted 30 degrees to the left.\n"
        "- The top half of its box body, the gold comb, the fan face and both lime eyes are out. The rest is still hidden inside the vent, and two slats bend outward around it.\n"
        "- Its arm on the left side reaches down with a straight wrist and a closed fist pressing on the cloth. Its other fist grips the top edge of the vent. One yellow-toed boot is just coming over the lower edge.\n- "
        + FACE.format("ROKU"), p.ROKU, p.ROKU_FIST), f"{F}/4b_climb.png", False),
    ([B, ROKU], edit("- ROKU, same size and same spot as before, has just landed: deep crouch, both knees bent, both boots flat and wide apart on the cloth, box body tipped forward 15 degrees.\n"
        "- The arm on the left side of the frame punches straight down so its fist is planted on the cloth between the boots, wrist straight, four knuckles down. The other arm is out behind for balance, elbow bent, "
        "fist closed.\n- Two small round cream dust puffs beside the boots and three tiny speed ticks above its head.\n- ROKU still has exactly two arms and two legs.\n- "
        + FACE.format("ROKU"), p.ROKU, p.ROKU_FIST), f"{F}/4c_land.png", False),
    ([B], edit("- Remove the room behind him: window, grill, curtain, rod, wall, lamp and humidifier.\n- Replace it with manga focus lines converging on the point between his eyes and ROKU: long sharp tapered wedges, "
        "vivid purple on the left half, teal on the right half, over near-black indigo with halftone dots in the dark gaps. Varied widths, hand-inked edges.\n"
        "- The desk cloth, laptop, mug, ROKU and all of him stay exactly as they are, with their red and cyan edges."), f"{F}/4e_lines.png", False),
    ([f"{O}/p5_base.png"], "From this image keep ONLY the robot in exactly the same pose, position, size, line work and colours: box body, fan, both eyes, both arms, the giant fist with four fingers and thumb, both legs. "
     "Everything else is fully transparent: no room, no furniture, no speed lines, no sparks. Clean black outer contour.", f"{F}/5c_punch.png", True),
]
if __name__ == "__main__":
    for a, b in (("p1_shut", "1a_shut"), ("p1_half", "1b_half"), ("p1_base", "1c_open"), ("p2_city", "2_city"), ("p2_front", "2_front"), ("p3_base", "3a_room"), ("p3_lamp_on", "3b_lamp_on"),
                 ("p3_him", "3_him"), ("v2_windup_take2", "5a_loaded"), ("v3_windup_take2", "5b_drive"), ("p5_c_burst", "5d_burst")): shutil.copy(f"{O}/{a}.png", f"{F}/{b}.png")
    im = Image.open(f"{V}/set/plate_A_wide.png").convert("RGB"); k = 2.0  # real plate, camera rolled 10 degrees
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS).rotate(-10, Image.BICUBIC)
    x, y = im.width // 2, im.height // 2 - 60; im.crop((x - 1024, y - 576, x + 1024, y + 576)).save(f"{F}/5_room.png")
    with cf.ThreadPoolExecutor(5) as ex: list(ex.map(lambda j: call(*j), J))
