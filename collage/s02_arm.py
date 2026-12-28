"""his right arm, coming from his own shoulder.  python3 s02_arm.py feb:c feb:d ..."""
import sys
from concurrent.futures import ThreadPoolExecutor
import gen
O = gen.ROOT + "/s02_reading/"
P = """EDIT OF IMAGE 1
Exactly the same picture, the same framing, every line at the same place: the hair, the head, the glasses, the clothes on the back, the left hand, the paper, the desk cloth, the window and the things on the desk stay completely identical.

ONLY HIS RIGHT ARM AND RIGHT HAND at the lower right are drawn new. The old arm that comes from the right corner is completely GONE, there is only the flowered desk cloth.

WHERE THE ARM COMES FROM: the young man sits at the left, his back is at the lower left, his right shoulder and elbow are just BELOW the picture, near the middle. So his right forearm comes up from the BOTTOM EDGE of the picture, %s, close to his body, and points up to the lower right corner of the paper. Nothing of him is in the right quarter of the picture.
THE HAND: his right hand seen from above, the back of the hand towards us. %s
THE WRIST is straight and calm, hand and forearm are one natural line, no bend, no knob. The wrist is a little narrower than the back of the hand, the forearm gets thicker towards the bottom edge, strong and relaxed. The arm is as large as the left arm in the picture, not larger.
Exactly four fingers and one thumb. The thumb of a RIGHT hand seen from above is on the LEFT side.
%s
Same style: bold black ink outlines, cel shading, fine hatching, the same light and colours, a soft shadow under the hand. No text."""
V = dict(c=("between 58 and 72 percent of the width, almost vertical, leaning a little to the right", "It lies relaxed at the lower right corner of the paper, the thumb lies on the top sheet near the corner, the index finger is a little lifted under the edge of the sheet, so the corner of the top sheet is slightly bent up, ready to turn. The other fingers rest softly curled beside the paper at the right."),
         d=("between 62 and 76 percent of the width, leaning a little to the left", "Its fingers point up and slightly to the left, the thumb and the index finger pinch the lower right corner of the top sheet and lift it a little, the other three fingers are softly curled under the hand."))
SL = dict(jan="The cuff of the maroon cable knit sweater is pushed up, visible at the bottom edge.", feb="The rolled up linen sleeve is visible at the bottom edge.", mar="The arm is completely bare, no sleeve.", apr="The arm is completely bare, no sleeve, his shirt has short sleeves.", may1="The end of the rust brown raglan sleeve is visible at the bottom edge.", may2="The pushed up plaid pyjama sleeve is visible at the bottom edge.")
X = "\nImage 2 is the same scene on another day. Take ONLY the right arm and the right hand from it: exactly the same place, the same size, the same pose, the same corner of the sheet. The clothes, the light and the things on the desk are those of image 1."
def go(s): n, v = s.split(":"); return gen.call([O + n + "_w.png"] + ([O + "feb_arm_d.png"] if n != "feb" else []), P % (*V[v], SL[n]) + (X if n != "feb" else ""), O + f"{n}_arm_{v}.png")
with ThreadPoolExecutor(6) as p: list(p.map(go, sys.argv[1:]))
