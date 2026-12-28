#!/bin/bash
cd "$(dirname "$0")/.."; RG=$2:$3 exec python3 s12/scene.py $1 < /dev/null
