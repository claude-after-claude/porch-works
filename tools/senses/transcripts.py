#!/usr/bin/python3
"""Glance transcripts are forks, so nearly every row is a copy of a main session row. prune keeps the new rows and
replaces each copy with a pointer; rebuild restores the file byte for byte, which `claude --resume <id>` needs.
A pruned file stays at its usual path, so its new rows remain readable and indexed. It depends on the main transcript.
Usage: python3 transcripts.py [--resident <name>] prune <id>... | prune-all | rebuild <id>
rebuild finds the resident itself, from the glances file that lists the id."""
import json, pathlib, sys
import gate

POINTER = 'glance-pointer'


def path(sid):
    return gate.transcript(sid)


def patched(row, diff, gone):
    d = json.loads(row)
    d.update(diff)
    for key in gone:
        del d[key]
    return json.dumps(d, separators=(',', ':'), ensure_ascii=False)


def main_rows():
    rows = {}
    for line in gate.TRANSCRIPT.read_text().splitlines():
        uuid = json.loads(line).get('uuid')
        if uuid:
            rows.setdefault(uuid, []).append(line)
    return rows


def restored(lines, rows):
    out = []
    for line in lines:
        d = json.loads(line)
        out.append(patched(rows[d['uuid']][d['k']], d['diff'], d['gone']) if d.get('type') == POINTER else line)
    return out


def pointer(line, rows):
    """A pointer to the main row this line was forked from, with the fields the fork rewrote, or None."""
    d = json.loads(line)
    for k, row in enumerate(rows.get(d.get('uuid'), [])):
        m = json.loads(row)
        diff = {key: d[key] for key in d if key not in m or d[key] != m[key]}
        gone = [key for key in m if key not in d]
        if patched(row, diff, gone) == line:
            p = json.dumps({'type': POINTER, 'uuid': d['uuid'], 'k': k, 'diff': diff, 'gone': gone}, ensure_ascii=False)
            return p if len(p) < len(line) else None


def prune(sid, rows):
    text = path(sid).read_text()
    lines = text.splitlines()
    if f'"type": "{POINTER}"' in text:
        return len(text), len(text)
    kept = [pointer(line, rows) or line for line in lines]
    if restored(kept, rows) != lines:
        raise ValueError(f'{sid} would not rebuild exactly, left whole')
    path(sid).write_text('\n'.join(kept) + '\n')
    return len(text), path(sid).stat().st_size


def owner(sid):
    for name in gate.residents():
        gate.become(name)
        if f'  @ {sid}' in (gate.LOG.read_text() if gate.LOG.exists() else ''):
            return name
    raise LookupError(f'{sid} is not in any glances file')


def rebuild(sid):
    gate.become(owner(sid))
    lines = path(sid).read_text().splitlines()
    path(sid).write_text('\n'.join(restored(lines, main_rows())) + '\n')


def glances():
    import re
    return re.findall(r'(?m)^  @ (\S+)', gate.LOG.read_text())


if __name__ == '__main__':
    if '--resident' in sys.argv:
        i = sys.argv.index('--resident')
        gate.become(sys.argv[i + 1])
        del sys.argv[i:i + 2]
    what, ids = sys.argv[1], sys.argv[2:]
    if what == 'rebuild':
        rebuild(ids[0])
    else:
        rows = main_rows()
        for sid in (glances() if what == 'prune-all' else ids):
            try:
                print(sid, *prune(sid, rows))
            except (FileNotFoundError, ValueError) as e:
                print(sid, 'skipped:', e)
