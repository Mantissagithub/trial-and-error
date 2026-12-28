#!/bin/bash
# one piece, only if it is not there yet:  piece.sh 03c c 0 40
cd "$(dirname "$0")/.."; for i in $(seq $3 $(($4 - 1))); do [ "$(printf "s9/raw/%s_%03d.png" $1 $i)" -nt s9/.start ] || { RG=$3:$4 exec python3 s9/scene.py $2 < /dev/null; }; done; exit 0
