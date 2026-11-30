# Module 9 demos: watch queues work

Five small Python files. Each one runs the code from the slides with print lines added, so you can watch every enqueue, every dequeue, every minute of a simulation and every wave of a search.

## Before class

- Python 3.12 or newer, and VS Code with the Python extension.
- Download this folder, then in VS Code choose File > Open Folder and pick `module9_demos`.

## Run a demo

- Open a file and click the Run button (the triangle, top right). Or type in the terminal: `python3 02_three_queues.py` (Windows: `py 02_three_queues.py`)
- Every file has `STEP = False` near the top. Change it to `STEP = True` and run again to go one step at a time: press Enter for the next step.

## Watch it in the debugger

1. Click just left of a line number to set a breakpoint: a red dot.
2. Press F5, then pick Python Debugger, then Python File.
3. VARIABLES: open `self` or the queue to see what is inside right now.
4. Keys: F5 runs to the next breakpoint. F10 steps over a line. F11 steps into a call. Shift+F5 stops.

The comment at the top of each file says exactly where to put the breakpoint.

## The demos

| File | Idea | What you'll see |
| --- | --- | --- |
| `01_queue_watch.py` | 1, first in, first out | a queue and a stack fed the same names, drawn after every step |
| `02_three_queues.py` | 2, three implementations | a circular queue's slots after every step, then a race: list, linked list, circular queue, deque |
| `03_deque_watch.py` | 3, deques | Play next vs. Add to queue, a palindrome check, and the last 3 songs played |
| `04_simulation_watch.py` | 4, simulations | the boba shop minute by minute, 100 random Fridays with 1 or 2 baristas, and hot potato |
| `05_bfs_watch.py` | 5, breadth first search | a grid filling in waves, degrees of connection, and BFS against DFS |

Every file ends with TRY IT questions. Predict first, then change the code and run it.
