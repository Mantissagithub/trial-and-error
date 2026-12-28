#!/bin/bash
# the new shot as part of the scene: clip 2 = 36 old frames, 254 new ones, the rest from frame 72
cd "$(dirname "$0")/.."; [ -f out/before/cut_2_read.mp4 ] || cp out/cut/2.mp4 out/before/cut_2_read.mp4
python3 - <<'P'
import cv2, subprocess, sys; sys.path.insert(0, "s2"); import read_plan as R
b="out/before/cut_2_read.mp4"; v=cv2.VideoCapture(b); F=[]
while (q:=v.read())[0]: F.append(q[1])
assert len(F)==382; N=[f"last/read/{k}_{i:03d}.png" for k in R.ORDER for i in range(R.SHOT[k][2])]; assert len(N)==254
e=subprocess.Popen(["ffmpeg","-nostdin","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-preset","fast","-crf","13","-threads","6","-pix_fmt","yuv420p","-video_track_timescale","12288","last/cut_2_new.mp4"],stdin=subprocess.PIPE)
for f in F[:36]+N+F[72:]: e.stdin.write((cv2.imread(f) if isinstance(f,str) else f).tobytes())
e.stdin.close(); assert e.wait()==0
P
ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 last/cut_2_new.mp4
