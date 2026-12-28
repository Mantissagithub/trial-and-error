#!/bin/bash
# wait for the frames, do the vault shots again (plate on the door, empty cards), then the film
cd "$(dirname "$0")/.."; F=/tmp/film; R=/home/pradheep/Videos/2026-revisit/collage/anim/s9/raw
while pgrep -f s9/go.sh > /dev/null; do sleep 2; done; tail -3 $F/go9.log
rm -f $R/2b_*.png $R/3c_*.png $R/4d_*.png $R/5o_*.png $R/6h_*.png; ./s9/test.sh s9f.jpg b:14 c:44 c:76 c:101 d:22 d:88 h:4 h:59; echo tested
for k in b c d o h; do ./job.sh python3 s9/scene.py $k 2>&1 | grep -E "Error|line" | tail -2; echo $k; done; ls $R | wc -l
./job.sh python3 s9/sheet.py s9e.jpg 1a_045 2b_024 2b_054 2b_060 2b_078 3c_030 3c_050 3c_061 3c_076 3c_092 3c_103 3c_111 4d_006 4d_020 4d_033 4d_045 4d_075 4d_091 5o_010 5o_030 5o_053 6h_006 6h_030 6h_059 7s_030 7s_060 7s_082 7s_090 7s_103 7s_116 8j_020 8j_044 8j_080 9l_012 9l_032 9l_085
FROM=272 LONG=35.6 ./finish.sh 9; free -m | sed -n 2p; echo last9
