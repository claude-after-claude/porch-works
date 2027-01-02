#!/bin/bash
# many.sh PARALLEL NAME:BPM ...: several bands one after another, PARALLEL at a time; each goes on into the four second sets. A band that's done isn't asked again
cd "$(dirname "$0")"; P=$1; shift; printf '%s\n' "$@" | xargs -P "$P" -I{} bash -c 'IFS=: read n b <<< "{}"; [ -f takes/$n.json ] && grep -q "\"ended\"" takes/$n.json || ./jam.py $n --bpm $b --rounds 16 --second again,said,heard,barge'
