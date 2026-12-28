"""six papers, six days. first the outfits.  python3 s02_reading.py [names]"""
import os, sys
from concurrent.futures import ThreadPoolExecutor
import gen
O = gen.ROOT + "/s02_reading/"; F = gen.ROOT + "/s02_morning/final/"
D = dict(
 jan=("A charcoal-free, thick, chunky cable knit sweater in deep muted MAROON, ribbed collar and cuffs, the sleeves pushed up to just below the elbows. No hood. The black headphones stay on his ears.", "Very early foggy winter dawn. Behind the window everything is pale grey blue mist, the trees and the city are only faint shapes. Soft cool light, no sun stripes on the desk, a little condensation on the glass.", "The white mug with steaming black coffee stands where it is in image 1."),
 feb=("A plain off-white LINEN KURTA with a small band collar, light natural folds, the sleeves rolled up in neat folds to the elbows. No headphones, his ear is visible.", "Bright clear midday. Pale blue sky, a few small white clouds, strong clean white light, short crisp shadows of the window bars on the desk.", "NO mug. Nothing at all stands on the desk at the upper right, only the empty flowered cloth."),
 mar=("A loose charcoal grey SLEEVELESS gym tee with wide arm holes, shoulders and arms bare. Strong natural upper arms and forearms, soft, homely, no bodybuilder veins. No headphones, his ear is visible.", "Late dusk turning into night. The last thin orange line over a dark blue city with small lit windows. A small brass desk lamp just outside the upper right corner throws a warm pool of light onto the paper, the rest of the desk is dark blue.", "NO mug. At the upper right stand THREE small empty glass tea tumblers with brown tea rings, two standing, one stacked into another."),
 apr=("A thin short-sleeved cotton shirt with a small LIGHT BLUE AND WHITE CHECK pattern, open collar, loose, forearms bare. A small sweat mark between the shoulder blades. No headphones, his ear is visible.", "Harsh hot summer afternoon. The sky is almost white, the trees shimmer in the heat, hard yellow sunlight, very sharp dark shadows of the window bars across the desk.", "NO mug. At the upper right a plain STEEL TUMBLER full of water with drops on the outside, and right behind it a small black round table fan, partly cut off by the picture edge."),
 may1=("A soft raglan tee: the body CREAM, the three-quarter sleeves RUST BROWN, ending just below the elbows. No hood. No headphones, his ear is visible.", "Heavy evening thunderstorm. Dark slate grey sky with one thin lightning far behind the city, rain runs in lines down the window, the trees bend in the wind. Dim cold grey light, one warm glow of a room lamp from the right.", "NO mug. At the upper right a small glass of milky brown CHAI with steam, and a small white saucer with three round biscuits, one of them bitten."),
 may2=("A soft worn flannel PYJAMA SHIRT, dark navy and burgundy large PLAID with thin cream lines, open collar with white piping, the sleeves pushed up to below the elbows. No headphones, his ear is visible.", "Two at night. Deep dark blue clear sky with a big pale full moon and a few stars, the city almost dark. Cool moonlight falls in pale blue stripes over the desk, one small warm light from the right on the paper.", "NO mug. At the upper right a small white ceramic BOWL with cut yellow orange MANGO cubes and a small fork in it."))
P = """EDIT OF IMAGE 1
Keep the same high over-the-shoulder camera, the same framing, the same young man seen from behind at the left with the same hair cut, the same black glasses, the same desk with the same dark blue cloth with small cream flowers, the same window with the same white bars, and the paper pile in exactly the same place with exactly the same outline and perspective. Same drawing style: bold black ink outlines, cel shading, fine hatching.
The camera is only a very little further back, so that more of his shoulders, his upper back and his sleeves can be seen in the lower left. The paper does not get covered.

THESE THINGS CHANGE
- CLOTHES: %s
- TIME AND WEATHER: %s
- ON THE DESK: %s
- The small robot is completely GONE. No robot, no robot hand anywhere, nothing green.
- The second pile of paper at the right edge is GONE, there is only the cloth.
- No coloured rim light, no pink, no cyan, no neon. Muted natural colours.

HANDS: exactly two hands, each with four fingers and one thumb. The left hand lies flat on the left edge of the paper. The right hand holds the lower right corner of the top sheet between thumb and index finger, as in image 1. Strong natural forearms, warm brown skin. Clearly connected to his body: the right forearm comes in from the bottom edge.
THE PAPER is completely EMPTY and white, no letters, no lines, no drawings. No text anywhere in the picture.
Image 2 is only his skin, hair and hands from the same film."""
def go(n): c, w, t = D[n]; return gen.call([F + "ots_a.png", F + "headphones.png"], P % (c.replace("A charcoal-free, thick", "A thick"), w, t), O + n + ".png")
L = dict(jan="The coffee mug is now EMPTY, only a thin dark coffee ring at the bottom inside, no steam.", mar="The three glass tea tumblers are GONE. Only the empty flowered cloth is there, with the same pattern and the same light.", may1="The glass of chai is now almost empty, only a finger of chai left, no steam. The saucer is empty, only a few crumbs.", may2="The bowl is almost empty, only two mango cubes and the fork are left.")
def later(n): return gen.call([O + n + ".png"], "EDIT OF IMAGE 1\nExactly the same picture, the same framing, every line at the same place. ONE thing changes, at the upper right on the desk: " + L[n] + "\nThe object stays at exactly the same place with the same size and the same outline. Everything else stays completely identical. No text.", O + n + "_later.png")
if __name__ == "__main__" and sys.argv[1:] == ["later"]:
    with ThreadPoolExecutor(4) as p: list(p.map(later, L))
elif __name__ == "__main__":
    with ThreadPoolExecutor(6) as p: list(p.map(go, sys.argv[1:] or D))
