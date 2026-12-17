#!/usr/bin/env python3
# Midnight, from the pillow's side of the bed.
import os, stat

TIMESTAMP = "12:00 a.m. — "
GRIEVANCES = [
    "you flipped me four times",
    "cried into the cool side",
    "and still chose your phone",
]
SIGN_OFF = "I'm not mad; I'm memory foam, and I remember everything."


def build_message():
    body = ", ".join(GRIEVANCES[:-1]) + ", " + GRIEVANCES[-1] + ". "
    return TIMESTAMP + body[0].upper() + body[1:] + SIGN_OFF


message = build_message()
assert 1 <= len(message) <= 200, len(message)
assert message.count("\n") == 0
assert message.startswith("12:00") and "memory foam" in message

folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(message + "\n")
os.chmod(path, 0o644)
assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
print(message)
print("length:", len(message))
