#!/bin/bash
cd "$(dirname "$0")/.."; RG=$2:$3 exec python3 tr/bridge.py $1 < /dev/null
