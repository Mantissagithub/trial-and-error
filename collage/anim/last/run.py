"""the last repairs.  python3 last/run.py <scene> <shot> <from> <to>  -> last/<scene>/raw, then graded into last/fin"""
import importlib.util, os, sys, glob
s, k, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); T = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(T); sys.path.insert(0, A); r = f"{T}/{s}/raw"; os.makedirs(T + "/fin", exist_ok=True)
import cv2, post
def load(p): q = importlib.util.spec_from_file_location("m", p); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
if s == "s14": sys.path.insert(0, A + "/tr"); import bridge as B; Z = B.Z; Z.M.P = Z.G.P = Z.C.P = Z.P; Z.C.R = r
else: Z = load(f"{A}/{s}/scene.py")
cv2.setNumThreads(2); Z.R = r; Z.frames = getattr(Z, "C", Z).frames = lambda _: range(a, b)
if s == "s5":  # this one has no parts, it only saves what is asked for
    o = Z.save; Z.save = lambda q, i, f: a <= i < b and o(q, i, f)
getattr(Z, k + "_")()
