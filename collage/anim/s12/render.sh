#!/bin/bash
# acts one after the other, then ink
cd "$(dirname "$0")/.."; S=/tmp/film; A=${@:-offer nope gulp tada mount}
./job.sh ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s12/acts.py -- $A > $S/b12.log 2>&1 || grep -B7 "script failed" $S/b12.log
cd s12/acts; for a in $A; do ls ${a}_*.png | grep -v '_id\|_ink' | xargs ../../ink -t; done; ls *_ink.png | wc -l; rm -f /home/pradheep/Videos/2026-revisit/collage/anim/s12/acts/*_id.png
