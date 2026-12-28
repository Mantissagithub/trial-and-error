import concurrent.futures as cf
from anatomy import HIS_ARMS, ROKU_FIST
from bench_effort import V, MC, ROKU, STYLE, HIM, BOT
from gen import ROOT, call
from s01_cold_open import KEEP
O, M = f"{ROOT}/s01_cold_open", f"{ROOT}/bg_mockups"
WIDE = f"{V}/set/plate_A_wide.png"
P4 = (f"{STYLE} Redraw the FIRST image with the same low camera resting on the desk, same room, lamp, window, laptop, mug and framing, but new arms. {HIM} {BOT} "
      "POSE: he leans over the desk toward the robot, weight on both forearms, looking down at it with a small one-sided smirk. "
      "On the left side of the frame his right forearm lies on the patterned cloth pointing toward the camera and ends in a firm relaxed fist resting on the cloth, knuckles toward us, fully visible. "
      "On the right side his left forearm comes down behind the laptop's rear corner and his left hand rests on top of the laptop base, all four fingers draped over the edge, fully visible. "
      f"{HIS_ARMS} The small robot stands on the cloth in the gap between his fist and the laptop vent, overlapping neither hand, fists on its hips, body tilted back so its lime eyes look up at him.")
P5 = (f"{BOT} {ROKU_FIST} Draw ONLY this robot on a fully transparent background, no room, no effects. Mid-air, the instant before throwing a straight punch at the camera. "
      "POSE: torso twisted like a boxer, fan face still toward the viewer. The arm on the RIGHT side of the frame is the punching arm: upper arm pulled back behind the body, elbow bent at a sharp "
      "90 degrees and pointing away behind it, forearm level, the clenched fist cocked beside its body at mid height with the knuckles aimed straight at the camera. The arm on the LEFT side is the guard: "
      "elbow bent, closed fist held up in front of the body. Knees tucked, both boots visible. Lime eyes narrowed, focused. The whole robot fits inside the frame, centred, about 60 percent of the frame height.")
J = [([f"{O}/p4_base.png", MC, ROKU], P4, f"{O}/v2_p4_take{t}.png", False) for t in "12"]
J += [([ROKU, f"{O}/p5_base.png"], P5 + " The second image shows the punch that follows this pose: same robot, same arm.", f"{O}/v2_windup_take{t}.png", True) for t in "12"]
J += [
    ([f"{O}/p2_base.png"], KEEP + "inside the one lit window, the small table lamp is switched off, a dark unlit lampshade. The window is lit only by the pale blue laptop screen.",
     f"{O}/p2_city.png", False),
    ([f"{O}/p3_base.png", WIDE], KEEP + "the table lamp on the desk is now switched on, giving a small pool of soft cream light on the desk cloth, curtain and wall right around it. "
     "The rest of the room stays dark and the laptop stays glowing.", f"{O}/p3_lamp_on.png", False),
    ([f"{O}/p5_base.png", WIDE], KEEP + "remove the robot completely and show the room behind it. The window is ONE flat, straight two-pane window with the white diamond grill on one flat wall, "
     "all at the same tilt. The laptop and mug sit on the patterned desk. The bed is a separate piece of furniture to the right of the desk, with a gap between them.", f"{O}/p5_room.png", False)]
if __name__ == "__main__":
    with cf.ThreadPoolExecutor(7) as ex: list(ex.map(lambda j: call(*j), J))
