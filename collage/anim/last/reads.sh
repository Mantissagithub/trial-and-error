#!/bin/bash
cd "$(dirname "$0")/.."; r(){ python3 s2/read.py $@ || echo FAILED $@; }
[ -n "$PILES" ] && for k in feb mar apr may1 may2; do ~/.local/bin/blender -b -t 4 --python-exit-code 1 -P s2/read_pages.py -- $k pile 0 0 > last/log/pile_$k.txt 2>&1 || echo FAILED $k; done
(r jan 0 46; r feb 0 20) & (r mar 0 66) & (r apr 0 35; r feb 20 34) & (r may1 0 40; r may2 0 33) & wait; ls last/read | wc -l
