#!/bin/bash
cd "$(dirname "$0")/.."; S=/tmp/film
./job.sh xargs -P 3 -L 1 ./fix2/piece.sh < fix2/.p3 2>&1 | grep -v WARN | tail -4
./job.sh python3 fix2/plan.py 11 12 14 2>&1 | tail -3 || exit 1; python3 tr/ends.py
printf '8 0 41\n8 41 82\n' | ./job.sh xargs -P 2 -L 1 ./tr/piece.sh 2>&1 | grep -v WARN | tail -2
./job.sh python3 tr/cut.py 8 && ./job.sh ./mux.sh || exit 1
(ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv film_so_far.mp4) & (nice python3 tr/check.py | grep -E "GOOD|LOOK") & (python3 - <<'Q'
import cv2,json,numpy as np
ins=json.load(open("mix/ins.json")); mv=lambda k:k+int(round(sum(g for _,g,a in ins if a<=k)*24)); f=cv2.VideoCapture("film_so_far.mp4"); r=[]
for n,k,L in (("banana",8176+556,(6,20,25,33,46,60,70)),("why",8776+331,(4,40,58)),("tries",8776+431,(12,62)),("wall",10956+336,(60,95,140,185))):
    b=mv(k); print(n,f"{b/24//60:.0f}:{b/24%60:04.1f}")
    for i in L: f.set(1,b+i); a=cv2.resize(f.read()[1],(640,360),interpolation=cv2.INTER_AREA); cv2.putText(a,f"{n} {i}",(6,22),0,.6,(80,255,255),2); r.append(a)
r+=[r[0]*0]*(-len(r)%4); cv2.imwrite("/tmp/film/r3.jpg",np.vstack([np.hstack(r[q:q+4]) for q in range(0,len(r),4)]))
Q
) & wait
