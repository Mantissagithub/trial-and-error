#!/bin/bash
# SMOKE=<folder> ./job.sh bash s12/lean_all.sh     all frames, three at a time
cd "$(dirname "$0")/.."; for q in ${@:-p:62 w:106 t:48 b:82 tries:127}; do k=${q%:*}; n=${q#*:}; for ((a=0;a<n;a+=27)); do e=$((a+27<n?a+27:n)); [ $(ls s12/lean/${k}_*.png 2>/dev/null | sed "s/.*_0*\([0-9]\)/\1/;s/.png//" | awk -v a=$a -v e=$e "\$1>=a&&\$1<e" | wc -l) = $((e-a)) ] || echo $k $a $e; done; done | xargs -P 3 -L 1 bash -c 'RG=$1:$2 python3 s12/lean.py $0 || echo FAILED $0 $1'
