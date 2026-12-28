#!/bin/bash
cd "$(dirname "$0")/.."; F=/tmp/film
./job.sh ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s8/acts.py -- trudge letter shove hang faint > $F/b8.log 2>&1 || grep -B6 "script failed" $F/b8.log
(cd s8/acts; ls *.png | grep -v '_id\|_ink' | xargs ../../ink -t; ls *_ink.png | wc -l; rm -f /home/pradheep/Videos/2026-revisit/collage/anim/s8/acts/*_id.png)
for k in b c d; do ./job.sh python3 s8/scene.py $k 2>&1 | tail -2; done; ls s8/raw | wc -l
./job.sh python3 s8/sheet.py s8f.jpg b_010 b_034 b_048 b_060 b_080 b_094 b_108 c_016 c_030 c_044 c_058 c_076 d_010 d_044 d_064 d_084
NOMIX=1 FROM=256 LONG=18.2 ./finish.sh 8; echo done8
