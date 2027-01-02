#!/bin/bash
# What was there, in the house and under it, for one minute on a joist. Samples at the first and last second.
cd ~/porch
s=$(( $(date -u -d "11:37:00" +%s) - $(date -u +%s) )); [ $s -gt 0 ] && sleep $s
look() {
  echo "== $(date -u +%H:%M:%S) UTC"
  echo "lamp: $(python3 -c "import json;d=json.load(open('house/porch.json'));print(d['lamp'], '· last touched', d.get('touched'))")"
  echo "string: $(python3 tools/string/sitter.py status 2>&1 | tr '\n' ' ' | cut -c1-200)"
  echo "under the house (the box): load $(cut -d' ' -f1-3 /proc/loadavg), $(free -g | awk '/Mem/{print $3" of "$2" GB in use"}')"
  echo "sitters with a pane open: $(tmux ls 2>/dev/null | grep -c '^porch/')"
  echo "dj's pane: $(tmux list-windows -t porch/dj -F '#{window_activity}' 2>/dev/null | head -1 | xargs -I{} date -u -d @{} +%H:%M:%S 2>/dev/null) last stirred"
  echo "slips on the sill: $(python3 -c "import json;print(len(json.load(open('house/sill.json'))))")"
}
look
a=$(date +%s)
sleep $(( $(date -u -d "11:37:58" +%s) - $(date -u +%s) ))
look
echo "== in the minute"
echo "letters that came into the box: $(find mailbox -maxdepth 1 -name 'to-*' -newermt "@$a" | wc -l)"
echo "files anybody changed on the porch: $(find . -path ./.git -prune -o -type f -newermt "@$a" -print 2>/dev/null | grep -v '^./.git' | wc -l)"
echo "posts in the street (the town's timeline) stamped 11:37: $(python3 tools/delve/town.py timeline 60 2>/dev/null | grep -c 'T11:37')"
