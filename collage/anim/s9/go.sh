#!/bin/bash
cd "$(dirname "$0")/.."; ./s9/render.sh back; find /home/pradheep/Videos/2026-revisit/collage/anim/s9/raw -name '*.png' -delete
s=$(date +%s); for k in ${@:-a b c d o h s j l}; do ./job.sh python3 s9/scene.py $k 2>&1 | grep -E "Error|line" | tail -2; echo "$k $(ls s9/raw | wc -l) frames, $(( $(date +%s) - s )) s"; done; echo done9
