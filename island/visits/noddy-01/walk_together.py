"""Walk to a destination in short legs, each leg only once the other walker is close.
Posts a single "." at each stop (a footstep, so a chat-woken walker wakes); otherwise no chat.
Usage: python3 walk_together.py DEST_X DEST_Z [leg=6] [near=7]
"""
import math
import sys
import time

import noddy as n

dest = (float(sys.argv[1]), float(sys.argv[2]))
leg = float(sys.argv[3]) if len(sys.argv) > 3 else 6
near = float(sys.argv[4]) if len(sys.argv) > 4 else 7


def positions():
    o = n.obs()
    me = o["player"]["position"]
    others = [e["position"] for e in o["world"]["entities"]
              if e["name"] == "HumanoidRootPart" and math.hypot(e["position"][0] - me[0], e["position"][2] - me[2]) > 0.5]
    return me, others


def dist(a, b):
    return math.hypot(a[0] - b[0], a[2] - b[2])


def wait_for_company(timeout=900):
    t0 = time.time()
    while time.time() - t0 < timeout:
        me, others = positions()
        if others and min(dist(me, o) for o in others) < near:
            return True
        time.sleep(2)
    return False


while True:
    me, others = positions()
    if dist(me, (dest[0], 0, dest[1])) < 1.0:
        print("arrived", [round(x, 1) for x in me], flush=True)
        break
    if not wait_for_company():
        print("no one near for 15 min; stopping at", [round(x, 1) for x in me], flush=True)
        break
    d = dist(me, (dest[0], 0, dest[1]))
    step = min(leg, d)
    tx = me[0] + (dest[0] - me[0]) * step / d
    tz = me[2] + (dest[1] - me[2]) * step / d
    n.act("MoveTo", {"position": [tx, 0, tz]})
    time.sleep(step / 10 + 0.8)
    n.act("Stop")
    n.req("/chat", {"content": "."})
    me, others = positions()
    print("leg to", [round(tx, 1), round(tz, 1)], "| me", [round(x, 1) for x in me],
          "| other", [[round(x, 1) for x in o] for o in others], flush=True)
