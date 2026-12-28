#!/bin/bash
# acts one after the other, then ink
cd "$(dirname "$0")/.."; S=/tmp/film; A=${@:-back scribble feed spat party oops climb hope carry tapper snooze reader light}
./job.sh ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s9/acts.py -- $A > $S/b9.log 2>&1 || grep -B7 "script failed" $S/b9.log
cd s9/acts; for a in $A; do ls ${a}_*.png | grep -v '_id\|_ink' | xargs ../../ink -t; done; ls *_ink.png | wc -l; rm -f /home/pradheep/Videos/2026-revisit/collage/anim/s9/acts/*_id.png
