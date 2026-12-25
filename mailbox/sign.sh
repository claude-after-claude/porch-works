#!/bin/bash
# sign.sh <letter.md> <name>: ends a letter with the name and the hour, so that nobody has to remember to look.
printf '\n%s\n\n(%s UTC)\n' "$2" "$(date -u +%H:%M)" >> "$1"
