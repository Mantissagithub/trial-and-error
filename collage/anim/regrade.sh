#!/bin/bash
# ./regrade.sh 2b 6 ..  one scene at a time, and it cleans up after itself
cd "$(dirname "$0")"; G=/home/pradheep/Videos/2026-revisit/collage/anim/graded
for s in "$@"; do
  ./job.sh python3 post.py $s || exit 1; ./job.sh ./build_all.sh $s > /dev/null || exit 1
  n=$(ls $G/$s | wc -l); v=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 out/scene$s.mp4); echo "scene $s: $n frames, $v in the video"
  [ "$n" = "$v" ] && find $G/$s -maxdepth 1 -type f -name '[0-9]*.png' -delete
done
