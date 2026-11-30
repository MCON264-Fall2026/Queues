"""
Module 9 · Demo 3 · A deque: a line you can join or leave at either end
Goes with Idea 3: deques

RUN IT
    python 03_deque_watch.py

WATCH FOR
    - "Play next" puts a song at the FRONT (appendleft). "Add to queue"
      puts it at the BACK (append). Both are O(1).
    - The palindrome check takes one letter off each end until they disagree.
    - maxlen keeps only the newest items: the oldest falls off the other end.

ONE STEP AT A TIME
    Set STEP = True below and run again. Press Enter for the next step.
"""

from collections import deque

STEP = False


def show(line):
    print(line)
    if STEP:
        input("    (Enter for the next step) ")


print("========== a playlist queue ==========")
up_next = deque(["Espresso", "Birds of a Feather"])
show(f"start                     {list(up_next)}")
up_next.append("APT.")                    # Add to queue: the back
show(f"append('APT.')            {list(up_next)}")
up_next.appendleft("Good Luck, Babe!")    # Play next: the front
show(f"appendleft('Good Luck, Babe!') {list(up_next)}")
show(f"popleft() plays -> {up_next.popleft()!r}   {list(up_next)}")
show(f"pop() removes the last -> {up_next.pop()!r}   {list(up_next)}")
print()


def is_palindrome(text):
    letters = deque(ch.lower() for ch in text if ch.isalpha())
    while len(letters) > 1:
        first = letters.popleft()         # one off the front
        last = letters.pop()              # one off the back
        show(f"    compare {first!r} and {last!r}   left: {''.join(letters)}")
        if first != last:
            return False
    return True


print("========== palindromes ==========")
for word in ("racecar", "Was it a car or a cat I saw?", "queue"):
    print(f"is_palindrome({word!r})")
    print("   ->", is_palindrome(word))
print()

print("========== the last 3 songs you played ==========")
recent = deque(maxlen=3)
for song in ("Espresso", "APT.", "Pink Pony Club", "Good Luck, Babe!", "Die With A Smile"):
    recent.append(song)                   # the oldest falls off the front
    show(f"played {song!r:22} recent: {list(recent)}")

# TRY IT: predict first, then run.
# 1. d = deque([1, 2, 3]); d.appendleft(0); d.append(4); d.pop(); d.popleft()
#    What is d now?
# 2. Is "Taco cat" a palindrome to is_palindrome? Why?
