"""
Module 9 · Demo 5 · Breadth first search: explore in waves
Goes with Idea 5: BFS

RUN IT
    python 05_bfs_watch.py

WATCH FOR
    - The grid fills in waves: every square 1 step away, then 2, then 3...
      The queue holds the wave you are working on.
    - The first time BFS reaches the goal, that is the fewest steps.
    - Swap popleft() for pop() and the same code wanders deep instead: DFS.

ONE STEP AT A TIME
    Set STEP = True below and run again. Press Enter for the next wave.

IN THE DEBUGGER
    1. Put a breakpoint (red dot) on  r, c = queue.popleft()  in fewest_steps.
    2. Press F5, pick "Python Debugger", then "Python File".
    3. In VARIABLES, watch queue and dist. Press F5 again and again:
       the oldest square leaves the front, its new neighbors join the back.
"""

from collections import deque

STEP = False

GRID = [
    "S.....",
    "..##..",
    "......",
    ".##.#.",
    ".....G",
]


def find(grid, ch):
    for r, row in enumerate(grid):
        if ch in row:
            return (r, row.index(ch))


def neighbors(grid, r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):   # down, up, right, left
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#":
            yield nr, nc


# ---------------------------------------------------------------- the slide's BFS
def fewest_steps(grid, start, goal):
    queue = deque([start])
    dist = {start: 0}                     # also our "seen" set
    while queue:
        r, c = queue.popleft()            # oldest first = closest first
        if (r, c) == goal:
            return dist[(r, c)]
        for nr, nc in neighbors(grid, r, c):
            if (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                queue.append((nr, nc))
    return -1                             # the goal can't be reached


# ---------------------------------------------------------------- watch the waves
def draw(grid, dist):
    for r, row in enumerate(grid):
        cells = []
        for c, ch in enumerate(row):
            if ch == "#":
                cells.append(" #")
            elif (r, c) in dist:
                cells.append(f"{dist[(r, c)]:2}")
            else:
                cells.append(" .")
        print("        " + " ".join(cells))


def bfs_waves(grid, start):
    queue = deque([start])
    dist = {start: 0}
    wave = 0
    while queue:
        print(f"wave {wave}: queue = {list(queue)}")
        draw(grid, dist)
        if STEP:
            input("    (Enter for the next wave) ")
        for _ in range(len(queue)):       # every square in this wave
            r, c = queue.popleft()
            for nr, nc in neighbors(grid, r, c):
                if (nr, nc) not in dist:
                    dist[(nr, nc)] = dist[(r, c)] + 1
                    queue.append((nr, nc))
        wave += 1
    return dist


start, goal = find(GRID, "S"), find(GRID, "G")
print("========== BFS from S, one wave at a time ==========")
bfs_waves(GRID, start)
print("fewest steps from S to G:", fewest_steps(GRID, start, goal))
print()


# ---------------------------------------------------------------- friends of friends
FRIENDS = {
    "You": ["Maya", "Leo"],
    "Maya": ["You", "Ari", "Sam"],
    "Leo": ["You", "Sam"],
    "Ari": ["Maya", "Kai"],
    "Sam": ["Maya", "Leo", "Zoe"],
    "Kai": ["Ari"],
    "Zoe": ["Sam"],
}


def degrees(graph, me):
    queue = deque([me])
    degree = {me: 0}
    order = []
    while queue:
        person = queue.popleft()
        order.append(person)
        for friend in graph[person]:
            if friend not in degree:
                degree[friend] = degree[person] + 1
                queue.append(friend)
    return order, degree


print("========== degrees of connection from You ==========")
order, degree = degrees(FRIENDS, "You")
print("visit order:", order)
for person in order[1:]:
    print(f"    {person:5} degree {degree[person]}")
print()


# ---------------------------------------------------------------- swap in a stack
def first_path_length(grid, start, goal, use_queue):
    frontier = deque([start])
    dist = {start: 0}
    while frontier:
        r, c = frontier.popleft() if use_queue else frontier.pop()
        if (r, c) == goal:
            return dist[(r, c)]
        for nr, nc in neighbors(grid, r, c):
            if (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                frontier.append((nr, nc))
    return -1


print("========== the same search, queue against stack ==========")
print("popleft() (BFS) reaches G after", first_path_length(GRID, start, goal, True), "steps")
print("pop()     (DFS) reaches G after", first_path_length(GRID, start, goal, False), "steps")

# TRY IT: predict first, then run.
# 1. Turn the "." at row 2, column 3 into "#". What does fewest_steps return now?
# 2. Add Zoe to Kai's friends (and Kai to Zoe's). Does anyone's degree change?
