"""takes the fades off the scenes and lines everything up.  python3 tr/cut.py [bridges to encode again]  -> out/film_list.txt"""
import os, re, subprocess, sys
from ends import J, LEN, MORE
T = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(T) + "/out"); os.makedirs("cut", exist_ok=True); X = ["-threads", "3", "-c:v", "libx264", "-preset", "fast", "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart"]
head = {b: h for _, _, b, h in J}; tail = {a: t for a, t, _, _ in J}; after = {a: q + 1 for q, (a, *_) in enumerate(J)}; L = []; run = lambda c: subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *c], check=True)
n_ = lambda p: int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))
for x in [s[5:-4] for s in re.findall(r"file '(.*)'", open("list.txt").read())]:
    p, h, t = f"scene{x}.mp4", head.get(x, 0), tail.get(x, 0); n = n_(p); K = [(k, i) for i, (y, k, _) in enumerate(MORE) if y == x]; E_ = [h] + [k for k, _ in K] + [n - t]
    for q, (u, v) in enumerate(zip(E_, E_[1:])):  # the scene in pieces, with what came in later between them
        c = f"cut/{x}{'abcdef'[q] if K else ''}.mp4"
        if not os.path.exists(c) or os.path.getmtime(c) < os.path.getmtime(p) or n_(c) != v - u: run(["-i", p, "-vf", f"trim=start_frame={u}:end_frame={v},setpts=PTS-STARTPTS", "-r", "24", "-crf", "14", *X, c])
        L.append(c); q < len(K) and L.append(f"cut/m{K[q][1]}.mp4")
    if x in after:
        q = after[x]; c = f"cut/b{q}.mp4"
        if not os.path.exists(c) or str(q) in sys.argv[1:]: run(["-framerate", "24", "-i", f"{T}/raw/{q}_%03d.png", "-crf", "15", *X, c])
        L.append(c)
want = sum(n_(f"scene{x}.mp4") for x in re.findall(r"scene(.*?)\.mp4", open("list.txt").read())) + sum(l - t - h for l, (_, t, _, h) in zip(LEN, J)) + sum(n for *_, n in MORE); got = sum(n_(c) for c in L)
if want != got: print("FRAMES MISSING", got, "of", want); sys.exit(1)
open("film_list.txt", "w").write("".join(f"file '{c}'\n" for c in L)); print("frames", sum(n_(c) for c in L), "=", sum(n_(c) for c in L) / 24)
