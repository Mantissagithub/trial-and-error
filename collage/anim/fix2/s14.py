"""shots of the last scene again, somewhere else.  python3 fix2/s14.py k from to"""
import os, sys; k, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); sys.argv = sys.argv[:1]; T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(T) + "/tr"); import bridge as B
Z = B.Z; r = T + "/r14"; os.makedirs(r, exist_ok=True); Z.R = Z.C.R = r; Z.frames = Z.C.frames = lambda _: range(a, b); Z.M.P = Z.G.P = Z.C.P = Z.P; getattr(Z, k + "_")()
