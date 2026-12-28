#!/bin/bash
# roku holds the phone from behind now: both acts again, then only the shots that use them
cd "$(dirname "$0")/.."
./job.sh bash -c 'for a in show gaze; do ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s6/acts.py -- $a 2>&1 | grep -E "Error" & done; wait'
cd s6/acts; ../../job.sh ../../ink -t $(ls | grep -E "^(show|gaze)_" | grep -v "_id\|_ink") > /dev/null; rm -f show_*_id.png gaze_*_id.png; cd ../..
./job.sh bash -c 'python3 s6/scene.py h & python3 s6/scene.py k & wait'
n=$(ls s6/raw/*.png | wc -l); m=$(find s6/raw -name '[hkl]_*.png' -newer s6/grip.sh | wc -l); echo "raw $n (960), new $m (168)"; [ $n = 960 ] && [ $m = 168 ]
