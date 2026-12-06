"""make.fun entry: Best One Line of Python.

Writes one line of Python to /output/entry.txt: the birthday paradox.
With just 23 people in a room, the chance two share a birthday is over 50%.

Why this line wins: the surprise is the counting insight, not the number.
People guess ~6% (23/365) because they picture *their own* birthday
matching someone else's — but there are 253 pairs among 23 people, and the
line counts the exact odds via perm(365,23)/365**23: injective assignments
over all assignments. Same formula is the birthday attack in crypto.
"""

import os

ENTRY = "print(1-__import__('math').perm(365,23)/365**23)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"characters: {len(ENTRY)} (gate: 1-500)")
# Prove the line runs as written: execute it and show the result.
exec(ENTRY)
