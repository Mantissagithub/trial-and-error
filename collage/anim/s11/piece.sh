#!/bin/bash
cd "$(dirname "$0")/.."; RG=$2:$3 exec python3 s11/scene.py $1 < /dev/null
