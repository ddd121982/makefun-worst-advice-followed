"""One Line: The Worst Advice You Ever Actually Followed.

Three candidates weighed against the lessons file:
1. "just wing the speech" (no cost, no number, flat ending),
2. "buy the dip" with a money loss (crowded cluster, and a
   number anyone could invent),
3. "never back up, it slows you down": 214 photos on one dead
   drive, and the wedding now exists only in other people's
   group chats. Irreversible loss plus a precise count.
Picked 3: the cost is unrecoverable, the evidence is exact,
and it ends on the surviving copies, not a moral. Gate: 140.
"""

import os

LINE = (
    "'Never back up, it slows you down': 214 photos, one dead "
    "drive, and my wedding now lives in other people's group chats."
)


def sanity(line):
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, gate is 140")
    if "214" not in line:
        raise ValueError("the numeric evidence went missing")
    return line


def emit(line):
    target_dir = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


if __name__ == "__main__":
    text = sanity(LINE)
    saved = emit(text)
    print(text)
    print(f"[{len(text)}/140 chars -> {saved}]")
