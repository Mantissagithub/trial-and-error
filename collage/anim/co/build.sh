#!/bin/sh
# stitch the cold open. run after: scene.py plates eyes room title
set -e; cd "$(dirname "$0")/.."
python3 make_shot.py; python3 co/mid.py sheets; nice ./finish co/mid.txt; python3 co/mid.py post; python3 co/sound.py co/sound.wav
rm -rf co/seq; mkdir co/seq; i=0
for s in a c d e f; do for p in co/raw/${s}_*.png; do ln -s "../../$p" "co/seq/$(printf %04d $i).png"; i=$((i+1)); done; done; echo "$i frames"
nice ffmpeg -y -loglevel error -framerate 24 -i co/seq/%04d.png -i co/sound.wav -threads 2 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart cold_open_v3.mp4
