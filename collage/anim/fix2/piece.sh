#!/bin/bash
cd "$(dirname "$0")/.."; case $1 in 14*) exec python3 fix2/s14.py ${1#14} $2 $3 < /dev/null;; *) RG=$2:$3 exec python3 fix2/fix.py $1 < /dev/null;; esac
