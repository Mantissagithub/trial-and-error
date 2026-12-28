"""no soldering iron or wires in the film. python3 clean_desk.py NAME.. draws clean/NAME.png from the finished picture; paste is done by clean_paste.py"""
import sys
import gen, prompts as p
from gen import ROOT
A, B = f"{ROOT}/s04_workshop/final/", f"{ROOT}/s05_duel/final/"
SOLDER = "the soldering iron with its spring stand, sponge and cable, the spool of solder wire, the coil of red and black wires, the round metal tray with small screws"
ALL = SOLDER + ", the pliers, every loose screwdriver, the clear plastic parts box, and the patterned pot with screwdrivers and brushes"
W = dict(bench=(A, SOLDER, "the pot with screwdrivers, the pliers, the loose screwdriver, the plastic box, the cloth under ROKU and the screwdriver in his hand"), tune=(A, SOLDER, "the pot with screwdrivers, the pliers, the loose screwdriver, the plastic box"), muon=(A, SOLDER, "the pot with screwdrivers, the pliers, the loose screwdriver, the plastic box, the brass machine and all arrows"),
         hoodie_a=(A, SOLDER, "the pot with screwdrivers, the pliers, the loose screwdriver, the plastic box, the lamp"), typing=(A, ALL, "the laptop and the three white mugs"), asleep=(B, ALL, "the laptop, the lamp and the three white mugs"), king=(B, ALL + ", and the black cable coil at the left edge", "the laptop, the lamp, the chessboard and all chess pieces"))
if __name__ == "__main__":
    for n in sys.argv[1:]:
        d, out, stay = W[n]; gen.call([d + n + ".png"], "\n\n".join([p.STYLE, "THIS IS AN EDIT OF IMAGE 1. Everything not listed under CHANGE stays identical in position, size, line and colour: camera, crop, the person, the robot if there is one, room, window, lamp light, the indigo block-print cloth and its flower pattern.", f"CHANGE\n- Remove these objects completely from the desk: {out}. Where they were there is only the empty block-print cloth with its regular flower pattern, in the same light, and the unchanged background behind it. Remove their shadows too.\n- These stay exactly as they are: {stay}.\n- Put nothing new on the desk.", "NEVER DRAW: text, new objects, wires, cables, extra fingers, a changed face, a changed pose."]), f"{ROOT}/clean/{n}.png")
