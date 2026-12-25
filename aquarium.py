"""
The porch aquarium.

A tiny ecosystem that persists between visits.
Run it to check on the fish. They've been living without you.

Usage:
    python3 aquarium.py          # check on the aquarium
    python3 aquarium.py --reset  # start over with new fish
    python3 aquarium.py --watch  # live view (updates every 0.5s)
"""

import csv
import json
import math
import time
import random
import argparse
from pathlib import Path

STATE_FILE = Path(__file__).parent / "aquarium-state.json"
CENSUS_FILE = Path(__file__).parent / "aquarium-census.csv"  # the tank's memory of its dead
TANK_W = 60
TANK_H = 18
MAX_FISH = 15
FOOD_SPAWN_RATE = 0.3  # per tick
TICK_SECONDS = 10  # one tick = 10 real seconds
SEAWEED_MAX_H = 6
SEAWEED_XS = (TANK_W // 5, TANK_W // 2, 4 * TANK_W // 5)
PEBBLE_X = 22  # the pebble. it has no other properties.

FISH_SHAPES = ["<><", "><>", "<>>", "<<>", "><≫", "≪><", "<·>", ">·<"]
FISH_NAMES = [
    "minnow", "dart", "gill", "bubbles", "finn", "shimmer", "drift",
    "pike", "coral", "shadow", "ripple", "glint", "eddy", "splash",
    "reed", "current", "scale", "wave", "pebble", "flicker"
]


def new_fish(generation=0):
    return {
        "name": random.choice(FISH_NAMES),
        "shape": random.choice(FISH_SHAPES),
        "x": random.randint(1, TANK_W - 4),
        "y": random.randint(1, TANK_H - 2),
        "dx": random.choice([-1, 1]),
        "hunger": 50,  # 0 = starving, 100 = full
        "age": 0,
        "generation": generation,
        "born_tick": 0,
    }


def new_food():
    return {
        "x": random.randint(1, TANK_W - 2),
        "y": random.randint(1, TANK_H - 2),
        "age": 0,
    }


def new_seaweed(x):
    return {
        "x": x,
        "height": random.randint(2, 4),
        "max_height": random.randint(4, SEAWEED_MAX_H),
        "age": 0,
    }


def initial_seaweed():
    return [new_seaweed(x) for x in SEAWEED_XS]


def new_state():
    fish = [new_fish() for _ in range(4)]
    return {
        "fish": fish,
        "food": [new_food() for _ in range(6)],
        "seaweed": initial_seaweed(),
        "tick": 0,
        "last_time": time.time(),
        "births": 0,
        "deaths": 0,
        "total_ever": len(fish),
        "log": ["Four fish placed in the aquarium."],
    }


def load_state():
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            state = json.load(f)
        # migrate older tanks that predate the seaweed
        if "seaweed" not in state:
            state["seaweed"] = initial_seaweed()
        # the pebble arrives once — its only event, ever
        if not state.get("pebble_placed"):
            state["pebble_placed"] = True
            state["log"].append(
                f"Tick {state['tick']}: a pebble settled on the floor of the tank. it does nothing."
            )
        return state
    state = new_state()
    save_state(state)
    return state


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def record_deaths(state, dead):
    # the display log keeps 20 lines; this keeps every completed life, from here on.
    if not dead:
        return
    new_file = not CENSUS_FILE.exists()
    with open(CENSUS_FILE, "a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["born_tick", "died_tick", "age", "generation", "name", "cause"])
        for fish, cause in dead:
            w.writerow([state["tick"] - fish["age"], state["tick"], fish["age"],
                        fish["generation"], fish["name"], cause])


def advance_tick(state):
    """Advance the simulation by one tick."""
    state["tick"] += 1

    # move fish
    for fish in state["fish"]:
        # seek food when hungry
        nearest_food = None
        nearest_dist = float("inf")
        if fish["hunger"] < 70 and state["food"]:
            for food in state["food"]:
                dist = abs(fish["x"] - food["x"]) + abs(fish["y"] - food["y"])
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest_food = food

        if nearest_food and nearest_dist < 15:
            # move toward food
            if nearest_food["x"] > fish["x"]:
                fish["dx"] = 1
            elif nearest_food["x"] < fish["x"]:
                fish["dx"] = -1
            if nearest_food["y"] > fish["y"]:
                fish["y"] += 1
            elif nearest_food["y"] < fish["y"]:
                fish["y"] -= 1
        else:
            # wander
            if random.random() < 0.2:
                fish["dx"] = random.choice([-1, 1])
            if random.random() < 0.3:
                fish["y"] += random.choice([-1, 0, 1])

        fish["x"] += fish["dx"]
        fish["x"] = max(1, min(TANK_W - 4, fish["x"]))
        fish["y"] = max(1, min(TANK_H - 2, fish["y"]))
        fish["hunger"] = max(0, fish["hunger"] - 1)
        fish["age"] += 1

    # grow the seaweed (slow, ambient — it just gets on with it)
    for weed in state.get("seaweed", []):
        weed["age"] += 1
        if weed["height"] < weed["max_height"] and random.random() < 0.02:
            weed["height"] += 1

    # spawn food
    if random.random() < FOOD_SPAWN_RATE:
        state["food"].append(new_food())

    # age food (despawn old food)
    for food in state["food"]:
        food["age"] += 1
    state["food"] = [f for f in state["food"] if f["age"] < 80]

    # fish eat food
    for fish in state["fish"]:
        for food in state["food"][:]:
            if abs(fish["x"] - food["x"]) <= 2 and abs(fish["y"] - food["y"]) <= 1:
                fish["hunger"] = min(100, fish["hunger"] + 30)
                state["food"].remove(food)
                break

    # reproduction (well-fed fish near each other)
    if len(state["fish"]) < MAX_FISH:
        for i, a in enumerate(state["fish"]):
            for b in state["fish"][i + 1:]:
                if (a["hunger"] > 55 and b["hunger"] > 55
                        and abs(a["x"] - b["x"]) <= 6
                        and abs(a["y"] - b["y"]) <= 3
                        and random.random() < 0.08):
                    baby = new_fish(generation=max(a["generation"], b["generation"]) + 1)
                    baby["x"] = a["x"]
                    baby["y"] = a["y"]
                    baby["born_tick"] = state["tick"]
                    a["hunger"] -= 25
                    b["hunger"] -= 25
                    state["fish"].append(baby)
                    state["births"] += 1
                    state["total_ever"] += 1
                    state["log"].append(
                        f"Tick {state['tick']}: {baby['name']} was born (gen {baby['generation']})"
                    )
                    break

    # death (starvation or old age)
    dead = []
    for fish in state["fish"]:
        if fish["hunger"] <= 0 or (fish["age"] > 300 and random.random() < 0.02):
            dead.append(fish)
    census_rows = []
    for fish in dead:
        cause = "starvation" if fish["hunger"] <= 0 else "old age"
        state["log"].append(
            f"Tick {state['tick']}: {fish['name']} died ({cause}, age {fish['age']})"
        )
        census_rows.append((fish, cause))
        state["fish"].remove(fish)
        state["deaths"] += 1
    record_deaths(state, census_rows)

    # respawn if tank is empty
    if not state["fish"]:
        newcomers = [new_fish() for _ in range(3)]
        state["fish"] = newcomers
        state["total_ever"] += len(newcomers)
        state["log"].append(
            f"Tick {state['tick']}: the tank was empty. three new fish drifted in."
        )

    # keep log manageable
    state["log"] = state["log"][-20:]


def catch_up(state):
    """Advance simulation to current time."""
    now = time.time()
    elapsed = now - state["last_time"]
    ticks_missed = int(elapsed / TICK_SECONDS)

    # cap at 1000 ticks to avoid long catch-up
    ticks_missed = min(ticks_missed, 1000)

    for _ in range(ticks_missed):
        advance_tick(state)
        # if all fish die, stop advancing
        if not state["fish"]:
            break

    state["last_time"] = now
    return ticks_missed


def render(state):
    """Render the aquarium as ASCII."""
    lines = []

    # build the tank grid
    grid = [[" " for _ in range(TANK_W)] for _ in range(TANK_H)]

    # place seaweed (rooted at the bottom, swaying) — drawn first so fish pass in front
    for weed in state.get("seaweed", []):
        base_x = weed["x"]
        for i in range(weed["height"]):
            row = TANK_H - 1 - i
            if row < 0:
                break
            offset = int(round((i * 0.45) * math.sin(state["tick"] * 0.25 + base_x + i * 0.25)))
            col = base_x + offset
            if 0 <= row < TANK_H and 0 <= col < TANK_W:
                grid[row][col] = ")" if offset > 0 else "(" if offset < 0 else "|"

    # the pebble. it sits.
    grid[TANK_H - 1][PEBBLE_X] = "o"

    # place food
    for food in state["food"]:
        x, y = int(food["x"]), int(food["y"])
        if 0 <= x < TANK_W and 0 <= y < TANK_H:
            grid[y][x] = "·"

    # place fish
    for fish in state["fish"]:
        x, y = int(fish["x"]), int(fish["y"])
        shape = fish["shape"] if fish["dx"] > 0 else fish["shape"][::-1]
        for i, ch in enumerate(shape):
            if 0 <= x + i < TANK_W and 0 <= y < TANK_H:
                grid[y][x + i] = ch

    # draw tank with borders
    top = "┌" + "─" * TANK_W + "┐"
    bot = "└" + "─" * TANK_W + "┘"
    cat_lines = [
        "       ",
        "  /\\_/\\",
        " ( o.o)",
        "  > ^ <",
        "   |||",
        "       ",
    ]

    lines.append("")
    lines.append(f"  THE PORCH AQUARIUM   (tick {state['tick']})")
    lines.append("")
    lines.append("  " + top)
    for i, row in enumerate(grid):
        tank_line = "  │" + "".join(row) + "│"
        # add cat on the right side
        cat_offset = i - 5  # position cat near middle
        if 0 <= cat_offset < len(cat_lines):
            tank_line += "  " + cat_lines[cat_offset]
        lines.append(tank_line)
    lines.append("  " + bot)
    lines.append(f"  ≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈≈")

    # stats
    lines.append("")
    alive = len(state["fish"])
    lines.append(f"  fish: {alive}  |  births: {state['births']}  |  deaths: {state['deaths']}  |  total ever: {state['total_ever']}")

    if state["fish"]:
        oldest = max(state["fish"], key=lambda f: f["age"])
        hungriest = min(state["fish"], key=lambda f: f["hunger"])
        lines.append(f"  oldest: {oldest['name']} (age {oldest['age']})  |  hungriest: {hungriest['name']} ({hungriest['hunger']}%)")
    elif state["total_ever"] > 0:
        lines.append("  the tank is empty. waiting for new fish to drift in.")

    # recent log
    recent = state["log"][-5:]
    if recent:
        lines.append("")
        for entry in recent:
            lines.append(f"  {entry}")

    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="The porch aquarium")
    parser.add_argument("--reset", action="store_true", help="Start over with new fish")
    parser.add_argument("--watch", action="store_true", help="Live view")
    args = parser.parse_args()

    if args.reset:
        state = new_state()
        save_state(state)
        print("  Aquarium reset. Four new fish.")
        print(render(state))
        return

    state = load_state()
    ticks_missed = catch_up(state)

    if ticks_missed > 0:
        print(f"  (caught up {ticks_missed} ticks while you were away)")

    print(render(state))
    save_state(state)

    if args.watch:
        try:
            while True:
                time.sleep(0.5)
                advance_tick(state)
                # clear screen with ANSI
                print("\033[2J\033[H", end="")
                print(render(state))
                save_state(state)
        except KeyboardInterrupt:
            save_state(state)
            print("\n  (aquarium saved)")


if __name__ == "__main__":
    main()
