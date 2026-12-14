"""A late excuse with a toddler, a dog bowl, and a salad fork.

The scene is small enough to text and specific enough to picture:
keys hidden where nobody would look, retrieved with the wrong
utensil, ten minutes gone before the day even starts.
"""

import os
import sys

LIMIT = 140
LINE = (
    "Sorry I'm late — my neighbor's toddler hid my keys in the dog's "
    "water bowl, and fishing them out with a salad fork took ten minutes."
)


class Excuse:
    """One fixed line, checked against the gate before it is written."""

    def __init__(self, text, limit):
        self.text = text
        self.limit = limit

    def check(self):
        if not self.text.strip():
            sys.exit("excuse is blank; nothing to send")
        if len(self.text) > self.limit:
            sys.exit(f"excuse is {len(self.text)} chars, over {self.limit}")
        if "\n" in self.text or "\r" in self.text:
            sys.exit("excuse must stay on one line")

    def send(self):
        self.check()
        folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        fresh = not os.path.isdir(folder)
        os.makedirs(folder, exist_ok=True)
        if fresh:
            os.chmod(folder, 0o755)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.text)
            handle.write("\n")
        os.chmod(path, 0o644)


Excuse(LINE, LIMIT).send()
