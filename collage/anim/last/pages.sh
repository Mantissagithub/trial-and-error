#!/bin/bash
cd "$(dirname "$0")/.."; b="$HOME/.local/bin/blender -b -t 3 --python-exit-code 1 -P s2/read_pages.py --"; go(){ $b $@ > last/log/pg_$1_$2.txt 2>&1 || echo FAILED $@; }
(go jan air 4 45; go feb pile 0 0; go feb air 4 33; go feb low 4 33; go mar pile 0 0; go apr pile 0 0; go apr air 4 34; go apr low 4 34) & (go jan low 4 45; go mar air 4 65; go may1 pile 0 0; go may2 pile 0 0; go may2 air 4 32) & (go mar low 4 65; go may1 air 4 39; go may1 low 4 39; go may2 low 4 32) & wait; echo ok
