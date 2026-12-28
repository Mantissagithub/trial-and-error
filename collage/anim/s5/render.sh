#!/bin/zsh
cd "$(dirname "$0")/.."
for g in "tiptoe hike deadpan medal coyote" "fall fly bow slam sneeze" "staredown squash snatch invite speech"; do nice ~/.local/bin/blender -b --python-exit-code 1 -P s5/acts.py -- ${=g} 2>&1 | grep -E "Error|line [0-9]" & done; wait
cd s5/acts; ../../ink -t $(find . -name '*.png' ! -name '*_id.png' ! -name '*_ink.png'); echo done $(ls *_ink.png | wc -l)
