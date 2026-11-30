"""
Module 9 · Demo 1 · First in, first out
Goes with Idea 1: FIFO

RUN IT
    python 01_queue_watch.py

WATCH FOR
    - The queue: people join at the back and leave from the front, so the
      first one in is the first one out.
    - The stack, fed the same names: the LAST one in comes out first.

ONE STEP AT A TIME
    Set STEP = True below and run again. Press Enter for the next step.
"""

STEP = False          # True: wait for Enter after every step


def show(line):
    """Print one step, and wait if STEP is True."""
    print(line)
    if STEP:
        input("    (Enter for the next step) ")


def draw_queue(items):
    """Front on the left, back on the right."""
    inside = " | ".join(items) if items else "(empty)"
    print(f"        front -> {inside} <- back")


# A queue built on a Python list: the back is the end, the front is index 0.
line = []

print("============ the queue ============")
for name in ("Maya", "Leo", "Ari"):
    line.append(name)                     # enqueue: join the back
    show(f"enqueue({name!r})")
    draw_queue(line)

served = line.pop(0)                      # dequeue: leave from the front
show(f"dequeue() -> {served!r}")
draw_queue(line)

line.append("Sam")
show("enqueue('Sam')")
draw_queue(line)

served = line.pop(0)
show(f"dequeue() -> {served!r}")
draw_queue(line)

show(f"peek() -> {line[0]!r}   (looks at the front, takes nothing)")
draw_queue(line)
print()

# The same names on a stack: push and pop at the same end.
pile = []
print("============ the stack, same names ============")
for name in ("Maya", "Leo", "Ari"):
    pile.append(name)
show(f"pushed Maya, Leo, Ari   pile: {pile}")
show(f"pop() -> {pile.pop()!r}   the last one in comes out first")
print()
print("queue: first in, first out.  stack: last in, first out.")

# TRY IT: predict first, then run.
# 1. enqueue A, B, C, dequeue, enqueue D, dequeue, dequeue. What is left?
# 2. Which name would a stack give back first for the same steps?
