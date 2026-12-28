#!/bin/bash
# all acts, three blenders side by side, then ink
cd "$(dirname "$0")/.."; S=/tmp/film
r() { nice ~/.local/bin/blender -b -t 3 --python-exit-code 1 -P sj/acts.py -- "$@" > $S/bl_$1.log 2>&1 || { echo "FAIL $*"; grep -B3 "script failed" $S/bl_$1.log; }; }
r write teach pupil & r rage catch nodder & r lean huff sulk & wait
cd sj/acts; ls *.png | grep -v '_id\|_ink' | xargs ../../ink -t; ls *_ink.png | wc -l
