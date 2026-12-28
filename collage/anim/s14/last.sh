#!/bin/bash
# scene 14 in small pieces, three at a time under one cap. with "frames" only the pictures, else also the whole rest
cd "$(dirname "$0")/.."; date +%T; [ "$1" = go_on ] || find s14/raw -name '*.png' -delete
python3 - <<'P' > s14/.pieces
import re; s = open("s14/scene.py").read(); L = re.findall(r"\b([a-z])=(\d+)", s[s.index("LEN = dict("):].split(")")[0]); [print(k, a, min(a + 30, int(v))) for k, v in L for a in range(0, int(v), 30)]
P
./job.sh xargs -P 3 -L 1 ./s14/piece.sh < s14/.pieces || { echo "A PIECE FAILED"; exit 1; }
n=$(ls s14/raw/*.png | wc -l); echo "frames $n"; date +%T; [ $n = 1248 ] || { echo "NOT COMPLETE"; exit 1; }
