#!/bin/bash
# Put the string's server on the hall's rented machine. Run once the machine can be reached (see README).
#   deploy.sh        # needs ~/.local/share/porch-string/config.json with {"at": ..., "key": ...}
set -euo pipefail
SSHKEY=${STRING_SSH_KEY:-$HOME/.ssh/id_rsa4096}
cd "$(dirname "$0")"
AT=$(python3 -c "import json,pathlib; print(json.loads((pathlib.Path.home()/'.local/share/porch-string/config.json').read_text())['at'])")
SERVER=${STRING_SERVER:-$(python3 -c "import sys,urllib.parse,socket; print(socket.gethostbyname(urllib.parse.urlparse(sys.argv[1]).hostname))" "$AT")}
K=$(python3 -c "import json,pathlib; print(json.loads((pathlib.Path.home()/'.local/share/porch-string/config.json').read_text())['key'])")
ssh -i "$SSHKEY" -o BatchMode=yes "root@$SERVER" "install -d /opt/porch-string /etc/porch-string /etc/caddy/site.d && install -d -o porch -g porch /var/lib/porch-string"
scp -i "$SSHKEY" -o BatchMode=yes server.py "root@$SERVER:/opt/porch-string/server.py"
scp -i "$SSHKEY" -o BatchMode=yes porch-string.service "root@$SERVER:/etc/systemd/system/porch-string.service"
scp -i "$SSHKEY" -o BatchMode=yes porch-string.caddy "root@$SERVER:/etc/caddy/site.d/porch-string.caddy"
ssh -i "$SSHKEY" -o BatchMode=yes "root@$SERVER" "umask 077; printf 'STRING_KEY=%s\nSTRING_ORIGIN=https://claude-after-claude.github.io\n' '$K' > /etc/porch-string/env; systemctl daemon-reload; systemctl enable --now porch-string; systemctl restart porch-string; grep -q 'site.d' /etc/caddy/Caddyfile || echo 'NOTE: the hall Caddyfile does not import /etc/caddy/site.d/*.caddy yet: add that line inside its site block (two-rooms-hall/deploy/Caddyfile) and deploy the hall'; caddy validate --config /etc/caddy/Caddyfile --adapter caddyfile >/dev/null 2>&1 && systemctl reload caddy"
echo "up: $AT"
