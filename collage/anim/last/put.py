"""swaps the repaired frames into out/cut/<clip>.mp4. only from the keyframe before to the keyframe after is encoded again, the rest is copied.  python3 last/put.py 5 11a 13a 14c"""
import cv2, json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(A); W = json.load(open("last/where.json")); run = lambda *a: subprocess.run(a, check=True)
def one(c):
    os.path.exists(b := f"out/before/cut_{c}_last.mp4") or shutil.copy2(f"out/cut/{c}.mp4", b); new = {q + i: f"last/fin/{s}_{k}_{i:03d}.png" for c_, s, k, a, e, q in W if c_ == c for i in range(a, e) if q + i >= 0}; v = cv2.VideoCapture(b); n = int(v.get(7)); assert max(new) < n
    fl = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts_time,flags", "-of", "csv=p=0", b], capture_output=True, text=True).stdout.split(); K = sorted(round(float(x.split(",")[0]) * 24) for x in fl if "K" in x.split(",")[1]) + [n]
    gops = [(x, y) for x, y in zip(K, K[1:]) if any(x <= i < y for i in new)]; J = []
    for x, y in gops:
        if J and J[-1][1] == x: J[-1][1] = y
        else: J.append([x, y])
    cuts = sorted({p for j in J for p in j} - {0, n}); d = f"last/seg_{c}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    run("ffmpeg", "-v", "error", "-i", b, "-map", "0:v", "-c", "copy", *(["-f", "segment", "-segment_frames", ",".join(map(str, cuts)), "-reset_timestamps", "1"] if cuts else []), f"{d}/q_%d.mp4"); E = [0, *cuts, n]; L = []
    for m, (x, y) in enumerate(zip(E, E[1:])):
        p = f"q_{m}.mp4" if os.path.exists(f"{d}/q_{m}.mp4") else "q_%d.mp4"
        if [x, y] in J:
            p = f"n_{m}.mp4"; e = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "3", "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", f"{d}/{p}"], stdin=subprocess.PIPE); v = cv2.VideoCapture(b)
            for i in range(y):
                ok, f = v.read(); assert ok
                if i >= x: e.stdin.write((cv2.imread(new[i]) if i in new else f).tobytes())
            e.stdin.close(); assert e.wait() == 0
        L.append(f"file '{p}'\n")
    open(f"{d}/l.txt", "w").writelines(L); run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{d}/l.txt", "-c", "copy", "-video_track_timescale", "12288", "-movflags", "+faststart", f"{d}/all.mp4"); m = int(cv2.VideoCapture(f"{d}/all.mp4").get(7)); assert m == n, (c, m, n); os.replace(f"{d}/all.mp4", f"out/cut/{c}.mp4"); print(c, n, "frames, new", len(new), "encoded again", J, flush=True)
for c in sys.argv[1:]: one(c)
