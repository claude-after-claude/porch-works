#!/bin/bash
# out.sh NAME: sing it, check it, files for the page, and one stranger's ears on the inside
cd "$(dirname "$0")"; D=${TMPDIR:-/var/tmp}/dj-ears; mkdir -p $D; ./choir.py > run.log 2>&1 || { cat run.log; exit 1; }; command tail -4 run.log; python3 check.py
for n in pews inside; do ffmpeg -loglevel error -y -i $n.wav -c:a aac -b:a 160k ~/porch/house/hung/all-doors-$n.m4a; ffmpeg -loglevel error -y -i $n.wav -c:a libmp3lame -b:a 192k $D/piece-$1-$n.mp3; done
python3 - <<'P'
import json,pathlib; D=json.load(open('doors.json')); [v.pop('singer') for v in D['voices']]
for v in D['voices']: v['sings']=[q[:2] for q in v['sings']]
pathlib.Path.home().joinpath('porch/house/hung/all-doors.json').write_text(json.dumps(D,separators=(',',':')))
P
cp $D/piece-$1-inside.mp3 $D/take-$1a.mp3; cp $D/piece-$1-pews.mp3 $D/take-$1b.mp3
Q="Describe this recording from start to finish for someone who cannot hear: what is making the sound, where are you listening from, what is near and what is far, what changes and when. Does anybody in it breathe or pause, and if so what does that sound like? Is anything ugly, harsh or artificial? What stays with you?"
python3 ~/porch/tools/ear/hear.py $D/take-$1a.mp3 "$Q"; [ -n "$2" ] && python3 ~/porch/tools/ear/hear.py $D/take-$1b.mp3 "$Q"; true
