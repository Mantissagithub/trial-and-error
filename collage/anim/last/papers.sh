#!/bin/bash
cd "$(dirname "$0")/.."; b="$HOME/.local/bin/blender -b -t 4 --python-exit-code 1 -P"
$b title/title.py -- 28 41 > last/log/title.txt 2>&1 & $b s2/papers.py -- 0 21 > last/log/papers.txt 2>&1 & wait; python3 title/place.py & python3 s2/scene.py room & wait
python3 - <<'P'
import sys; sys.path[:0]=["."]; import post
from multiprocessing import Pool
L=[(f"co/raw/f_{i+6:03d}.png",f"last/fin/co_f_{i:03d}.png") for i in range(28,42)]+[(f"s2/raw/a_{i:03d}.png",f"last/fin/s2_a_{i:03d}.png") for i in range(22)]
with Pool(4) as p: p.map(post.one,L,3)
P
echo ok
