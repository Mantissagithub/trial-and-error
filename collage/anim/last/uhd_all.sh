#!/bin/bash
cd "$(dirname "$0")/.."; d=out/uhd; mkdir -p $d; t=298
last/uhd.sh $d/a.mp4 -t $t & last/uhd.sh $d/b.mp4 -ss $t & wait
printf "file 'a.mp4'\nfile 'b.mp4'\n" > $d/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $d/l.txt -i trial_and_error_2026.mp4 -map 0:v -map 1:a -c copy -tag:v hvc1 -metadata title="trial and error" -movflags +faststart trial_and_error_2026_4k.mp4 && echo made
