"""
Module 9 · Demo 4 · Simulate the line at a boba shop, then play hot potato
Goes with Idea 4: queue simulations

RUN IT
    python 04_simulation_watch.py

WATCH FOR
    - Minute by minute: who joins the line, who gets served, how long they waited.
    - Many random Fridays: the average wait with one barista, then with two.
    - Hot potato: the deque rotates, and every few passes someone is out.

ONE STEP AT A TIME
    Set STEP = True below and run again. Press Enter for the next step.

IN THE DEBUGGER
    1. Put a breakpoint (red dot) on  arrived = line.popleft()  in simulate.
    2. Press F5, pick "Python Debugger", then "Python File".
    3. In VARIABLES watch minute, line and waits. Press F5 again and again:
       one customer served each time.
"""

import random
from collections import deque

STEP = False


def show(line):
    print(line)
    if STEP:
        input("    (Enter for the next step) ")


# ---------------------------------------------------------------- the slide's simulation
def simulate(arrival_minutes, drink_minutes, trace=False):
    """One barista. Returns the list of waits, in serving order."""
    arrivals = deque(arrival_minutes)     # minute each customer walks in
    line = deque()                        # the queue: arrival minutes
    waits = []
    free_at = 0                           # minute the barista is free again
    minute = 0
    while arrivals or line:
        while arrivals and arrivals[0] == minute:
            line.append(arrivals.popleft())   # joins the back of the line
            if trace:
                show(f"minute {minute:2}: someone arrives      line: {list(line)}")
        if line and free_at <= minute:
            arrived = line.popleft()          # front of the line is served
            waits.append(minute - arrived)
            free_at = minute + drink_minutes
            if trace:
                show(f"minute {minute:2}: serve the one who came at {arrived}, waited {minute - arrived}"
                     f"   line: {list(line)}")
        minute += 1
    return waits


print("========== one barista, 3 minutes a drink ==========")
waits = simulate([0, 1, 2, 4, 5, 9], 3, trace=True)
print("waits:", waits, "  average:", sum(waits) / len(waits))
print()


# ---------------------------------------------------------------- many random Fridays
def friday(baristas, chance, drink_minutes, minutes=240, seed=None):
    """Each minute a customer arrives with probability `chance`."""
    rng = random.Random(seed)
    line = deque()
    free_at = [0] * baristas
    waits = []
    minute = 0
    while minute < minutes or line:
        if minute < minutes and rng.random() < chance:
            line.append(minute)
        for b in range(baristas):
            if line and free_at[b] <= minute:
                waits.append(minute - line.popleft())
                free_at[b] = minute + drink_minutes
        minute += 1
    return sum(waits) / len(waits)


print("========== 4 hours, a 30% chance of a new customer each minute ==========")
for baristas in (1, 2):
    averages = [friday(baristas, 0.3, 3, seed=s) for s in range(100)]
    print(f"{baristas} barista(s): average wait {sum(averages) / len(averages):5.1f} minutes "
          f"over 100 random Fridays")
print()


# ---------------------------------------------------------------- hot potato
def hot_potato(names, passes):
    circle = deque(names)
    while len(circle) > 1:
        for _ in range(passes):
            circle.append(circle.popleft())   # pass the potato: front to back
        out = circle.popleft()                # holding it when the music stops
        show(f"    {out} is out          still in: {list(circle)}")
    return circle[0]


print("========== hot potato, 3 passes each round ==========")
print("winner:", hot_potato(["Maya", "Leo", "Ari", "Sam", "Kai"], 3))

# TRY IT: predict first, then run.
# 1. Change the drink time to 2 minutes. What is the average wait now?
# 2. With 7 passes instead of 3, who wins hot potato?
