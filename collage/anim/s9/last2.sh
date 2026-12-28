#!/bin/bash
# all of scene 9 in small pieces, each its own process so memory goes back, three at a time under one cap. then the whole rest
cd "$(dirname "$0")/.."; set -o pipefail; [ "$1" = go_on ] || touch s9/.start; ORD=abcdohpjkgl
python3 - <<'P' > s9/.pieces
import re; s = open("s9/scene.py").read(); L = dict((k, int(v)) for k, v in re.findall(r"\b([a-z])=(\d+)", s[s.index("LEN = dict("):].split(")")[0]))
for n, k in enumerate("abcdohpjkgl"): [print(f"{n + 1:02d}{k}", k, a, min(a + 40, L[k])) for a in range(0, L[k], 40)]
P
./job.sh xargs -P 3 -L 1 ./s9/piece.sh < s9/.pieces || { echo "A PIECE FAILED"; exit 1; }  # three at a time, one shared cap
date +%T; n=$(ls s9/raw/*.png | wc -l); old=$(find s9/raw -name "*.png" ! -newer s9/.start | wc -l); echo "frames $n, old ones $old"; [ $n = 890 ] && [ $old = 0 ] || { echo "NOT COMPLETE"; exit 1; }
FROM=274 LONG=37.3 ./finish.sh 9
