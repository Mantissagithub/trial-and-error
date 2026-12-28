"""the review clip: attempts, the end of the dreamer, leanstral, smoke, first seconds of december.  python3 s12/lean_clip.py  -> review/leanstral.mp4 (nothing in the film changes)"""
import cv2, subprocess
def film(p, a, b):
    v = cv2.VideoCapture(p); v.set(1, a) if a == 0 else [v.grab() for _ in range(a)]
    for _ in range(a, b): ok, f = v.read(); assert ok; yield f
S = lambda n, a, b: (cv2.imread(f"s12/lean/{n}_{i:03d}.png") for i in range(a, b))
L = [S("tries", 0, 127), film("out/cut/12.mp4", 521, 905), S("p", 0, 62), S("w", 0, 34), S("t", 0, 48), S("w", 34, 106), S("b", 0, 82), film("out/cut/13a.mp4", 0, 48)]
e = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-ss", str(10119 / 24), "-t", str(857 / 24), "-i", "../../sound3/best/mix_lean.wav", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-threads", "6", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "review/leanstral.mp4"], stdin=subprocess.PIPE); n = 0
for g in L:
    for f in g: e.stdin.write(f.tobytes()); n += 1
e.stdin.close(); assert e.wait() == 0; print(n)
