#!/bin/bash
cd "$(dirname "$0")/.."; r(){ python3 last/run.py $@ < /dev/null > last/log/$1_$2_$3.txt 2>&1 || echo "FAILED $@"; }
(r s14 g 0 50; r s11 s 30 48) & (r s14 g 50 96; r s13 f 60 88) & (r s14 h 0 96; r s11 h 0 41) & wait; echo rendered
