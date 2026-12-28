#!/bin/bash
# from the new shots to the film.  ./fix2/finish2.sh
cd "$(dirname "$0")/.."; set -o pipefail
./job.sh python3 fix2/plan.py 2>&1 | grep -v WARN || exit 1
python3 tr/ends.py; printf '2 0 26\n2 26 51\n8 0 41\n8 41 82\n' | ./job.sh xargs -P 3 -L 1 ./tr/piece.sh 2>&1 | grep -v WARN; [ $(ls tr/raw/8_*.png | wc -l) = 82 ] || { echo BRIDGE; exit 1; }
./job.sh python3 tr/cut.py 2 8 || exit 1
./job.sh python3 mix/bridges.py > /dev/null || exit 1; ./job.sh python3 mix/join.py | tail -1 | cut -c1-300 || exit 1; ./job.sh ./mux.sh
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv film_so_far.mp4; ./job.sh ffmpeg -nostdin -hide_banner -i film_so_far.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak"; python3 tr/check.py; df -h / | tail -1
