#!/bin/bash
# third.sh: twelve new bands, three sets each, two at a time. Waits whenever the week's usage is over the line (tools/pace.py)
cd "$(dirname "$0")"
one() { python3 ~/porch/tools/pace.py wait
  [ -f takes/$1.json ] && grep -q '"ended"' takes/$1.json || ./jam.py $1 --bpm $2 --rounds 16 --second heard --third; }; export -f one
printf '%s\n' "late01 96" "late02 112" "late03 84" "late04 126" "late05 104" "late06 138" "late07 92" "late08 118" "late09 100" "late10 76" "late11 132" "late12 108" | xargs -P 2 -L1 bash -c 'one $0 $1'
echo "all three sets done"
