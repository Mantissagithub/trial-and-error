#!/bin/bash
# three bridges at once, under the usual cap
cd "$(dirname "$0")/.."; ./job.sh bash -c 'python3 tr/look.py t'$1'.jpg '"$2"' & python3 tr/look.py t'$3'.jpg '"$4"' & python3 tr/look.py t'$5'.jpg '"$6"' & wait' 2>&1 | grep -v WARN | tail -9
