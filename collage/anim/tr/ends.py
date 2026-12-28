"""the last clean frame of each scene and the first clean one of the next. tr/ends/<n>a.png and <n>b.png"""
import cv2, numpy as np, os
LEN = [86, 51, 57, 88, 57, 122, 56, 82, 82]  # how long each bridge is
MORE = [("13", 932, 48), ("14", 240, 24), ("14", 318, 24), ("14", 1196, 14), ("7", 362, 60), ("11", 168, 84), ("9", 866, 72)]  # scene, before which frame, how many new ones
T = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(T)
J = [("3", 5, "4", 9), ("4", 3, "5", 0), ("5", 0, "6", 9), ("6", 11, "7", 5), ("8", 0, "9", 9), ("9", 11, "10", 7), ("10", 4, "11", 4), ("11", 7, "12", 3), ("12", 6, "13", 4)]  # scene, faded frames at its end, next scene, faded frames at its start
def grab(x, i): c = cv2.VideoCapture(f"{A}/out/scene{x}.mp4"); n = int(c.get(7)); c.set(1, i if i >= 0 else n + i); return c.read()[1]
if __name__ == "__main__":
    for q, (a, ta, b, hb) in enumerate(J): cv2.imwrite(f"{T}/ends/{q + 1}a.png", grab(a, -1 - ta)); cv2.imwrite(f"{T}/ends/{q + 1}b.png", grab(b, hb))
    cv2.imwrite(f"{T}/ends/8a.png", cv2.imread(f"{A}/fix2/raw/banana_060.png"))  # he has a banana now
