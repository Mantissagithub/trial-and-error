#!/bin/bash
# inks the car. keeps the part maps when the third word is keep
cd "$(dirname "$0")/out"; ls ${1}*.png | grep -v '_id\|_ink' | xargs ../../ink $2; [ "$3" = keep ] || rm -f ${1}*_id.png
