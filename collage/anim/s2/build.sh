#!/bin/sh
# scene2.mp4, then both scenes in one file
set -e; cd "$(dirname "$0")/.."; python3 s2/sound.py s2/sound.wav; rm -rf s2/seq; mkdir s2/seq; i=0
for p in s2/raw/*.png; do ln -s "../../$p" "s2/seq/$(printf %04d $i).png"; i=$((i+1)); done; echo "$i frames"
nice ffmpeg -y -loglevel error -framerate 24 -i s2/seq/%04d.png -i s2/sound.wav -threads 2 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart scene2_v3.mp4; rm -rf s2/seq
printf "file '../cold_open_v3.mp4'\nfile '../scene2_v3.mp4'\n" > s2/list.txt; nice ffmpeg -y -loglevel error -f concat -safe 0 -i s2/list.txt -threads 2 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart film_so_far.mp4
