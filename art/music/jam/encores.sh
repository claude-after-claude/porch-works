#!/bin/bash
# encores.sh: tonight's other bands come back for a third set, two at a time, when the week's usage allows it; then every third set is played
cd "$(dirname "$0")"
one() { python3 ~/porch/tools/pace.py wait; python3 encore.py $1 > takes/encore-$1.log 2>&1; tail -1 takes/encore-$1.log; }; export -f one
printf '%s\n' band01 band02 band03 band04 band05 band06 band07 band08 band09 band10 band11 | xargs -P 2 -L1 bash -c 'one $0'
for n in band{01..12} late{01..04}; do [ -s sound/$n-third.m4a ] || nice -n 12 ./sound.py takes/$n.json third; done; echo "all encores done"
