#!/bin/bash
# acts one after the other, then ink
cd "$(dirname "$0")/.."; S=/tmp/film; A=${@:-count free babble sweat bears up rush}
./job.sh ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s10/acts.py -- $A > $S/b10.log 2>&1 || grep -B7 "script failed" $S/b10.log
cd s10/acts; for a in $A; do ls ${a}_*.png | grep -v '_id\|_ink' | xargs ../../ink -t; done; ls *_ink.png | wc -l; rm -f /home/pradheep/Videos/2026-revisit/collage/anim/s10/acts/*_id.png
