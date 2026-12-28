"""leanstral into the film: clip 12 with the real paper, clip lean, clip b9 with the short candle.  python3 s12/lean_in.py"""
import os, sys, json, subprocess, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(A); sys.path.insert(0, "last")
os.makedirs("last/fin", exist_ok=True); [shutil.copy2(f"s12/lean/tries_{i:03d}.png", f"last/fin/s12_tries_{i:03d}.png") for i in range(127)]
sys.argv = ["put"]; import put; put.W = [("12", "s12", "tries", 0, 127, 394)]; shutil.copy2("out/before/cut_12_before_lean.mp4", "out/before/cut_12_last.mp4"); put.one("12")
def enc(L, o):
    e = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "image2pipe", "-framerate", "24", "-c:v", "png", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "6", "-pix_fmt", "yuv420p", "-r", "24", "-video_track_timescale", "12288", "-movflags", "+faststart", o], stdin=subprocess.PIPE); [e.stdin.write(open(p, "rb").read()) for p in L]; e.stdin.close(); assert e.wait() == 0
q = lambda n, a, b: [f"s12/lean/{n}_{i:03d}.png" for i in range(a, b)]
enc(q("p", 0, 62) + q("w", 0, 34) + q("t", 0, 48) + q("w", 34, 106), "out/cut/lean.mp4"); enc(q("b", 0, 82), "out/cut/b9.mp4")
s = open("out/before/film_list_before_lean.txt").read(); a = "file 'cut/12.mp4'\n"; assert s.count(a) == 1; open("out/film_list.txt", "w").write(s.replace(a, a + "file 'cut/lean.mp4'\n"))
