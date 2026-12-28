"""puts the new shots into the finished scenes, frame for frame, and the extra frames aside.  the untouched scenes are kept in out/before"""
import cv2, glob, os, shutil, subprocess, sys, numpy as np
T = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(T); os.chdir(A); sys.path[:0] = [A, A + "/tr"]; import post; from multiprocessing import Pool
R = lambda n, a, b: [f"{T}/raw/{n}_{i:03d}.png" for i in range(a, b)]; O = dict(b="02b", d="04d", e="05e", f="06f", g="07g", h="08h", j="10j", n="14n", p="16p"); Q = lambda k, a, b: [f"{T}/r14/{O[k]}_{i:03d}.png" for i in range(a, b)]
PUT = {"9": [(866, R("jcard", 72, 86))], "4": [(0, R("lampa", 0, 34)), (256, R("lamph", 0, 12)), (268, R("lampi", 0, 28)), (526, R("lampo", 0, 54)), (66, R("tlab", 0, 36)), (136, R("muon", 0, 42)), (642, R("topk", 0, 124)), (774, R("marks", 0, 52))], "5": [(831, R("card", 0, 24)), (1010, R("void", 0, 86))], "10": [(0, R("desko", 0, 48)), (48, R("deskp", 0, 40)), (236, R("deskk", 0, 34))], "11": [(168, R("tape", 84, 92)), (556, R("banana", 0, 37))], "12": [(331, R("why", 0, 66)), (431, R("tries", 34, 127)), (524, R("give", 0, 34))], "13": [(850, R("board", 0, 82))], "14": [(48, Q("b", 0, 60)), (318, Q("f", 0, 18)), (336, Q("g", 0, 96)), (432, Q("h", 0, 96)), (576, Q("j", 0, 84)), (904, Q("n", 40, 104)), (1142, Q("p", 0, 54)), (1196, Q("p", 68, 120))]}
MORE = [R("board", 82, 130), Q("d", 72, 96), Q("e", 78, 102), Q("p", 54, 68), R("q0", 0, 60), R("tape", 0, 84), R("jcard", 0, 72)]
def look(p): f = cv2.imread(p).astype(np.float32) / 255; f = f * post.V if "/r14/" in p else f; f[:60] = 0; f[-60:] = 0; return (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8)
def enc(o): return subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "3", "-pix_fmt", "yuv420p", "-movflags", "+faststart", o], stdin=subprocess.PIPE)
def one(x):
    if isinstance(x, int): e = enc(f"out/cut/m{x}.mp4"); [e.stdin.write(look(p).tobytes()) for p in MORE[x]]; e.stdin.close(); return f"extra {x}: {len(MORE[x])}", e.wait()
    b = f"out/before/scene{x}.mp4"; os.path.exists(b) or shutil.copy2(f"out/scene{x}.mp4", b); new = {s + i: p for s, L in PUT[x] for i, p in enumerate(L)}; c = cv2.VideoCapture(b); n = int(c.get(7)); e = enc(f"out/scene{x}.tmp.mp4")
    for i in range(n): ok, f = c.read(); assert ok, (x, i); e.stdin.write((look(new[i]) if i in new else f).tobytes())
    e.stdin.close(); r = e.wait(); r == 0 and os.replace(f"out/scene{x}.tmp.mp4", f"out/scene{x}.mp4"); return f"scene {x}: {len(new)} of {n} frames new", r
if __name__ == "__main__":
    os.makedirs("out/before", exist_ok=True); os.makedirs("out/cut", exist_ok=True); miss = [p for L in [q for v in PUT.values() for _, q in v] + MORE for p in L if not os.path.exists(p)]
    if miss: print(len(miss), "frames missing", miss[:4]); sys.exit(1)
    with Pool(3) as P_: [print(r) for r in P_.imap_unordered(one, [int(q[1:]) if q[0] == "m" else q for q in sys.argv[1:]] or [*PUT, 0, 1, 2, 3, 4, 5])]
