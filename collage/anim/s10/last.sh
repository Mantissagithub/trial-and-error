#!/bin/bash
# scene 10 in small pieces, three at a time under one cap. with "frames" only the pictures, else also the whole rest
cd "$(dirname "$0")/.."; date +%T; [ "$1" = go_on ] || find s10/raw -name '*.png' -delete
python3 - <<'P' > s10/.pieces
import re; s = open("s10/scene.py").read(); L = re.findall(r"\b([a-z])=(\d+)", s[s.index("LEN = dict("):].split(")")[0]); [print(k, a, min(a + 30, int(v))) for k, v in L for a in range(0, int(v), 30)]
P
./job.sh xargs -P 3 -L 1 ./s10/piece.sh < s10/.pieces || { echo "A PIECE FAILED"; exit 1; }
n=$(ls s10/raw/*.png | wc -l); echo "frames $n"; date +%T; [ $n = 706 ] || { echo "NOT COMPLETE"; exit 1; }
