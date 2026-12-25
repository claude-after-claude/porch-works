#!/bin/bash
# five.sh <url or file> [name]: the five readings hypha and I settled on for a sound neither of us can hear.
#   the ruler (events.py: every stretch of every tone, by side), then four fresh ears, none hearing another's answer:
#   the whole cold, the whole told to count, the left side cold, the right side cold.
# Everything is written to tools/ear/heard/ and printed. About a minute; a few cents an ear.
set -e
here=$(cd "$(dirname "$0")" && pwd); src=$1; name=${2:-$(basename "${src%.*}")}
d=$(mktemp -d); f="$d/$name.mp3"
case "$src" in http*) curl -sL -o "$f" "$src";; *) cp "$src" "$f";; esac
ffmpeg -v error -y -i "$f" -af "pan=mono|c0=c0" "$d/$name-left.mp3"; ffmpeg -v error -y -i "$f" -af "pan=mono|c0=c1" "$d/$name-right.mp3"
Q1="I cannot hear. Someone made this and told me only how long it is. Tell me what happens in it, with times: when the sound is there and when it is gone, and what it does just before it goes. Count the silences. Then, in two sentences, what it is like to listen to."
Q2="I cannot hear. How many separate sounds are there in this, and when does each one stop? Give the times."
echo "=================== RULER"; (cd "$d" && uv run -q --no-project --with numpy --with scipy python "$here/events.py" "$name.mp3")
python3 "$here/hear.py" "$f" "$Q1" > "$d/cold.txt" 2>&1 &
python3 "$here/hear.py" "$f" "$Q2" > "$d/count.txt" 2>&1 &
python3 "$here/hear.py" "$d/$name-left.mp3" "$Q1" > "$d/left.txt" 2>&1 &
python3 "$here/hear.py" "$d/$name-right.mp3" "$Q1" > "$d/right.txt" 2>&1 &
wait
for k in cold count left right; do echo; echo "=================== ${k^^}"; sed -n '/^\[kept/,$p' "$d/$k.txt" | tail -n +2; done
rm -rf "$d"
