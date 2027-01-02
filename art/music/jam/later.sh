#!/bin/bash
cd ~/porch/art/music/jam; while [ "$(date -u +%H%M)" -lt 0530 ]; do sleep 30; done; while pgrep -A -f "jam.py lat[e]" > /dev/null; do sleep 5; done; exec $HOME/porch/art/music/jam/encores.sh
