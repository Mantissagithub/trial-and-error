#!/bin/sh
# graded frames + sounds -> one mp4 per scene, then the whole film.  ./build_all.sh [scenes to encode again]
set -e; cd "$(dirname "$0")"; mkdir -p out; python3 s3/sound.py s3/sound.wav; python3 s4/sound.py s4/sound.wav; [ -d s5 ] && python3 s5/sound.py s5/sound.wav
for s in "$@"; do case $s in 1) w=co/sound.wav;; *) w=s$s/sound.wav;; esac; [ -s $w ] || ffmpeg -nostdin -y -loglevel error -f lavfi -i anullsrc=r=48000:cl=stereo -t 60 $w; nice ffmpeg -y -loglevel error -framerate 24 -i graded/$s/%04d.png -i $w -threads 3 -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/scene$s.mp4; done
printf "file 'scene1.mp4'\nfile 'scene2.mp4'\nfile 'scene2b.mp4'\nfile 'scene3.mp4'\nfile 'scene4.mp4'\nfile 'scene5.mp4'\nfile 'scene6.mp4'\nfile 'scene7.mp4'\nfile 'scene8.mp4'\nfile 'scene9.mp4'\nfile 'scene10.mp4'\nfile 'scene11.mp4'\nfile 'scene12.mp4'\nfile 'scene13.mp4'\nfile 'scene14.mp4'\n" > out/list.txt
