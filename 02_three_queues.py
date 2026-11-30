"""
Module 9 · Demo 2 · Three ways to build a queue, then a race
Goes with Idea 2: a list, a linked list, and a circular queue

RUN IT
    python 02_three_queues.py

WATCH FOR
    - CircularQueue: the slots never move. front walks forward, and the
      next free slot wraps around to 0 with % capacity.
    - The race: the list's pop(0) shifts every item left on each dequeue,
      so it slows down as the line grows. The other two don't.

ONE STEP AT A TIME
    Set STEP = True below and run again. Press Enter for the next step.

IN THE DEBUGGER
    1. Put a breakpoint (red dot) on  item = self._data[self._front]
       inside CircularQueue.dequeue.
    2. Press F5, pick "Python Debugger", then "Python File".
    3. In VARIABLES, open self: watch _data, _front and _size.
    4. Press F5 again and again: _front walks 0, 1, 2, 3, 4, 5, then wraps to 0.
    5. Then press Shift+F5 to stop. The race at the end calls dequeue
       thousands of times, and the breakpoint would stop on every one.
"""

import time
from collections import deque

STEP = False          # True: wait for Enter after every step


def show(line):
    print(line)
    if STEP:
        input("    (Enter for the next step) ")


# ---------------------------------------------------------------- 1. a list
class ListQueue:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)          # back = the end: O(1)

    def dequeue(self):
        if not self._items:
            raise IndexError("dequeue from an empty queue")
        return self._items.pop(0)         # front = index 0: every item shifts, O(n)

    def __len__(self):
        return len(self._items)


# ---------------------------------------------------------------- 2. a linked list
class Node:
    def __init__(self, val, nxt=None):
        self.val = val
        self.nxt = nxt


class LinkedQueue:
    def __init__(self):
        self._front = None                # dequeue here
        self._back = None                 # enqueue here
        self._size = 0

    def enqueue(self, item):
        node = Node(item)
        if self._back is None:            # empty: it is the front and the back
            self._front = node
        else:
            self._back.nxt = node         # hook it on behind the back
        self._back = node
        self._size += 1

    def dequeue(self):
        if self._front is None:
            raise IndexError("dequeue from an empty queue")
        node = self._front
        self._front = node.nxt
        if self._front is None:           # that was the last one
            self._back = None
        self._size -= 1
        return node.val

    def __len__(self):
        return self._size


# ---------------------------------------------------------------- 3. a circular queue
class QueueFullError(Exception):
    pass


class CircularQueue:
    def __init__(self, capacity):
        self._data = [None] * capacity
        self._front = 0                   # index of the front item
        self._size = 0

    def enqueue(self, item):
        if self._size == len(self._data):
            raise QueueFullError("queue is full")
        back = (self._front + self._size) % len(self._data)
        self._data[back] = item
        self._size += 1

    def dequeue(self):
        if self._size == 0:
            raise IndexError("dequeue from an empty queue")
        item = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return item

    def __len__(self):
        return self._size


def draw_slots(q):
    """Print the circular queue's slots, with F under the front."""
    cells = " ".join(f"[{'.' if x is None else x}]" for x in q._data)
    marks = " ".join(" F " if i == q._front else "   " for i in range(len(q._data)))
    print("        index  " + " ".join(f" {i} " for i in range(len(q._data))))
    print("        slots  " + cells)
    print("               " + marks + f"   front = {q._front}, size = {q._size}")


print("========== CircularQueue(6), step by step ==========")
q = CircularQueue(6)
steps = [("enqueue", "A"), ("enqueue", "B"), ("enqueue", "C"), ("enqueue", "D"),
         ("dequeue", None), ("dequeue", None),
         ("enqueue", "E"), ("enqueue", "F"), ("enqueue", "G"), ("enqueue", "H"),
         ("enqueue", "I"), ("dequeue", None),
         ("dequeue", None), ("dequeue", None), ("dequeue", None), ("dequeue", None)]
for op, item in steps:
    if op == "enqueue":
        back = (q._front + q._size) % len(q._data)
        try:
            q.enqueue(item)
            show(f"enqueue({item!r}) -> slot ({q._front} + {q._size - 1}) % 6 = {back}")
        except QueueFullError as err:
            show(f"enqueue({item!r}) -> QueueFullError: {err}")
    else:
        old = q._front
        got = q.dequeue()
        show(f"dequeue() -> {got!r} from slot {old}, front moves to {q._front}")
    draw_slots(q)
print()


# ---------------------------------------------------------------- the race
def race(make, n):
    q = make()
    start = time.perf_counter()
    for i in range(n):
        q.enqueue(i)
    while len(q):
        q.dequeue()
    return time.perf_counter() - start


class DequeQueue:                         # collections.deque, for comparison
    def __init__(self):
        self._d = deque()

    def enqueue(self, item):
        self._d.append(item)

    def dequeue(self):
        return self._d.popleft()

    def __len__(self):
        return len(self._d)


print("========== n enqueues, then n dequeues (seconds) ==========")
print(f"{'n':>9} {'ListQueue':>11} {'LinkedQueue':>12} {'CircularQueue':>14} {'deque':>8}")
for n in (25_000, 50_000, 100_000):
    t1 = race(ListQueue, n)
    t2 = race(LinkedQueue, n)
    t3 = race(lambda: CircularQueue(n), n)
    t4 = race(DequeQueue, n)
    print(f"{n:>9,} {t1:>11.3f} {t2:>12.3f} {t3:>14.3f} {t4:>8.3f}")

# TRY IT: predict first, then run.
# 1. CircularQueue(4): enqueue 1, 2, 3, dequeue, dequeue, enqueue 4, 5, 6.
#    Which slot holds 6? Is the queue full now?
# 2. Double n again. Which column roughly quadruples? Why?
