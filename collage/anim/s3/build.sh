#!/bin/sh
# scene3.mp4, then all scenes in one file
set -e; cd "$(dirname "$0")/.."; python3 s3/sound.py s3/sound.wav; rm -rf s3/seq; mkdir s3/seq; i=0
for p in s3/raw/*.png; do ln -s "../../$p" "s3/seq/$(printf %04d $i).png"; i=$((i+1)); done; echo "$i frames"
nice ffmpeg -y -loglevel error -framerate 24 -i s3/seq/%04d.png -i s3/sound.wav -threads 2 -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart scene3_v1.mp4; rm -rf s3/seq
printf "file '../cold_open_v3.mp4'\nfile '../scene2_v3.mp4'\nfile '../scene3_v1.mp4'\n" > s3/list.txt; nice ffmpeg -y -loglevel error -f concat -safe 0 -i s3/list.txt -threads 2 -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart film_so_far.mp4
