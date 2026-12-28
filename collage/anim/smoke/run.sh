#!/bin/bash
# ./job.sh bash smoke/run.sh <folder>    builds and runs both, then tr/bridge.py 9 with SMOKE=<folder>
cd "$(dirname "$0")"; o=$1; mkdir -p $o; g++ -O3 -march=native -ffast-math -fopenmp smoke.cpp -o $o/smoke; python3 -c "
import sys; sys.path[:0]=['../tr']; import bridge as b
print(*[900*b.ez((i-18)/24.) for i in range(82)])" > $o/pan.txt
OMP_NUM_THREADS=2 PUSH=13 STOP=11 CCURL=.12 $o/smoke cloud - $o 34 & OMP_NUM_THREADS=6 PER=60000 PRE=40 NU=.36 BUOY=1.3 $o/smoke thread $o/pan.txt $o 10 & wait
