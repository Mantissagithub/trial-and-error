#!/bin/zsh
cd "$(dirname "$0")/.."
for g in "find hype" "read shy cover" "stop"; do nice ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s6/acts.py -- ${=g} 2>&1 | grep -E "Error|line [0-9]" & done; wait
cd s6/acts; ../../ink -t $(ls | grep -E "^(find|hype|read|shy|cover|stop)_" | grep -v _id | grep -v _ink); echo done $(ls *_ink.png | wc -l)
