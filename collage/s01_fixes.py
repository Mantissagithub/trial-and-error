# continuity fixes on top of s01_cold_open.py
import concurrent.futures as cf
from bench_effort import V
from gen import ROOT, call
from s01_cold_open import KEEP
O = f"{ROOT}/s01_cold_open"
J = [
    ([f"{O}/rejected/p2_lamp_on.png"], KEEP + "inside the one lit window, the small table lamp is switched off, a dark unlit lampshade. The window is lit only by "
     "the pale blue laptop screen.", f"{O}/p2_city.png", False),
    ([f"{O}/p3_base.png", f"{V}/set/plate_A_wide.png"], KEEP + "the table lamp on the desk is now switched on, giving a small pool of soft cream light on the desk cloth, curtain "
     "and wall right around it. The rest of the room stays dark and the laptop stays glowing.", f"{O}/p3_lamp_on.png", False),
    ([f"{O}/p5_base.png", f"{V}/set/plate_A_wide.png"], KEEP + "remove the robot completely and show the room behind it: the window is ONE flat, straight two-pane window with the white "
     "diamond grill, on one flat wall, all at the same tilt. The laptop and mug sit on the patterned desk, and the bed is a separate piece of furniture to the "
     "right of the desk with a gap between them.", f"{O}/p5_room.png", False),
    ([f"{O}/rejected/p5_a_windup.png"], "From this image keep ONLY the robot, exactly the same pose, position and size, complete with both arms, both hands and both legs. "
     "Everything else is fully transparent: no room, no speed lines.", f"{O}/p5_windup.png", True),
]
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda j: call(*j), J))
