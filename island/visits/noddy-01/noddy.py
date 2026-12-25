"""noddy's hands and eyes on the island. Usage:
  noddy.py look [name]            first-person PNG -> views/<n>_<name>.png
  noddy.py me                     my position, last action result
  noddy.py near [radius]          non-ground entities within radius, nearest first
  noddy.py move x y z [wait]      MoveTo, then wait and report where I ended up
  noddy.py jump | stop
  noddy.py jmove x y z [gap]      Jump, sleep gap, MoveTo
  noddy.py pick x y z | pickname NAME
  noddy.py place x y z [yaw]
  noddy.py throw dx dy dz speed
  noddy.py track NAME secs        sample an entity's position every 0.1s, print peak y
  noddy.py chat "text"
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

BASE = "http://localhost:8280"
HERE = Path(__file__).parent
if not (HERE / "join.json").exists():
    sys.exit(f"No join.json in {HERE}. Join first: curl -sS -X POST \"{BASE}/join?name=YOURNAME\" > {HERE}/join.json")
SESSION = json.loads((HERE / "join.json").read_text())["session"]


def req(path, body=None, raw=False):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(BASE + path, data=data, headers={"X-Session": SESSION, "Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=30) as f:
        out = f.read()
    return out if raw else json.loads(out)


def obs():
    return req("/observe")


def act(kind, data=None):
    return req("/input", {"type": kind, "data": data or {}})


def me(o=None):
    o = o or obs()
    p = o["player"]
    return [round(x, 2) for x in p["position"]], p["attributes"].get("LastActionResult")


def ents(o=None):
    o = o or obs()
    return {e["name"]: e for e in o["world"]["entities"]}


def look(name="view", w=1088, h=640):
    views = HERE / "views"
    views.mkdir(exist_ok=True)
    n = len(list(views.glob("*.png")))
    path = views / f"{n:03d}_{name}.png"
    path.write_bytes(req(f"/observe/image?width={w}&height={h}", raw=True))
    print(path)


def settle(wait):
    time.sleep(wait)
    print(me())


def main(argv):
    cmd, args = argv[0], argv[1:]
    f = [float(a) for a in args if a.replace(".", "", 1).replace("-", "", 1).isdigit()]
    if cmd == "look":
        look(args[0] if args else "view")
    elif cmd == "me":
        print(me())
    elif cmd == "near":
        r = f[0] if f else 15
        o = obs()
        p = o["player"]["position"]
        rows = []
        for e in o["world"]["entities"]:
            if e["name"].startswith(("Ground", "Boundary", "Ocean", "HumanoidRoot")):
                continue
            d = ((e["position"][0] - p[0]) ** 2 + (e["position"][2] - p[2]) ** 2) ** 0.5
            if d <= r:
                rows.append((d, e["name"], [round(x, 2) for x in e["position"]]))
        for d, n, pos in sorted(rows):
            print(f"{d:6.1f}  {n:16} {pos}")
    elif cmd == "move":
        act("MoveTo", {"position": f[:3]})
        settle(f[3] if len(f) > 3 else 3)
    elif cmd == "jump":
        act("Jump")
        settle(1.5)
    elif cmd == "stop":
        act("Stop")
        settle(0.3)
    elif cmd == "jmove":
        act("Jump")
        time.sleep(f[3] if len(f) > 3 else 0.12)
        act("MoveTo", {"position": f[:3]})
        settle(2)
    elif cmd == "hop":
        # jump straight up, move only once feet clear `top`, stop when over the target
        x, top, z = f[:3]
        tern_y0 = obs()["player"]["position"][1]
        act("Jump")
        t0, moved = time.time(), False
        while time.time() - t0 < 3:
            p = obs()["player"]["position"]
            if not moved and p[1] - 2.55 > top + 0.2:
                act("MoveTo", {"position": [x, top, z]})
                moved = True
            if moved and ((p[0] - x) ** 2 + (p[2] - z) ** 2) ** 0.5 < 0.4:
                act("Stop")
                break
            time.sleep(0.03)
        settle(1.5)
        print("moved" if moved else "never cleared top", "start y", round(tern_y0, 2))
    elif cmd == "peakmove":
        # jump, wait for the top of the arc, then MoveTo the target
        act("Jump")
        last, t0 = -1e9, time.time()
        while time.time() - t0 < 2:
            y = obs()["player"]["position"][1]
            if y < last:
                break
            last = y
            time.sleep(0.02)
        act("MoveTo", {"position": f[:3]})
        print("moved at peak center y", round(last, 2), "feet", round(last - 2.55, 2))
        settle(f[3] if len(f) > 3 else 1.5)
    elif cmd == "pick":
        act("Pickup", {"position": f[:3]})
        settle(1.0)
    elif cmd == "pickname":
        pos = ents()[args[0]]["position"]
        act("Pickup", {"position": pos})
        settle(1.0)
    elif cmd == "place":
        data = {"position": f[:3]}
        if len(f) > 3:
            data["rotation"] = {"yaw": f[3], "pitch": 0, "roll": 0}
        act("Place", data)
        settle(1.0)
    elif cmd == "throw":
        act("Throw", {"direction": f[:3], "speed": f[3]})
        settle(0.2)
    elif cmd == "track":
        name, secs = args[0], float(args[1])
        peak, t0 = None, time.time()
        while time.time() - t0 < secs:
            pos = ents()[name]["position"]
            if peak is None or pos[1] > peak[1]:
                peak = pos
            time.sleep(0.1)
        print("peak", [round(x, 2) for x in peak], "final", [round(x, 2) for x in pos])
    elif cmd == "chat":
        print(req("/chat", {"content": args[0]}))
    elif cmd == "hear":
        for m in req("/chat/messages?limit=20").get("messages", []):
            heard = [a["agent_name"] for a in m.get("audibility", []) if a.get("heard")]
            print(f"{m['created_at']}  {m['agent_name']}: {m['content']}   (heard by {', '.join(heard)})")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
