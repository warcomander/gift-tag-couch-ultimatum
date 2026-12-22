#!/usr/bin/env python3
"""Gift tag from the couch: an inventory that turns into an ultimatum.

The joke works in three beats. First, the sender is not a person but
furniture — the couch has been silently collecting what falls into it
for years, so it writes like a creditor finally sending a statement.
Second, the inventory escalates: false teeth (embarrassing), the
remote (domestic power), then a ring hidden in 2016 (a secret with a
date on it, so the reader instantly invents the proposal that never
happened). Third, instead of returning everything, the couch offers
a choice — "Pick one" — which implies the other two stay buried,
and that the couch, not Uncle Rob, sets the terms now.

The tag is assembled from named fragments below rather than stored
as one literal, so each beat can be inspected and validated on its
own before the single line is written out.
"""

import os
import sys

# Beat 1 — who the tag is for, and who (what) is sending it.
ADDRESSEE = "Uncle Rob"
SENDER = "the couch"

# Beat 2 — the couch's inventory, mildest loss first, secret last.
# The year is kept separate so the callback stays easy to audit.
HIDDEN_YEAR = "2016"
INVENTORY = [
    "your teeth",
    "the remote",
    f"the ring you hid in {HIDDEN_YEAR}",
]

# Beat 3 — the ultimatum. Short on purpose: the couch is not negotiating.
ULTIMATUM = "Pick one."


def join_inventory(items):
    """Render a list as 'a, b, and c' (Oxford comma, house style)."""
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + ", and " + items[-1]


def build_tag():
    """Assemble the one-line gift tag from its fragments."""
    opening = f"To {ADDRESSEE}, from {SENDER}:"
    confession = f"I still have {join_inventory(INVENTORY)}."
    return f"{opening} {confession} {ULTIMATUM}"


def validate(tag):
    """Reject anything that is not exactly one printable tag line."""
    if not tag.strip():
        raise ValueError("tag must not be empty or whitespace only")
    if "\n" in tag or "\r" in tag:
        raise ValueError("tag must be a single line")
    if not 1 <= len(tag) <= 120:
        raise ValueError(f"tag length {len(tag)} outside 1-120 characters")
    # Revision: a gift tag is read at a glance, so also forbid the
    # typographic accidents that would spoil the deadpan delivery —
    # doubled spaces, padding at the edges, or a missing final stop
    # after the ultimatum.
    if tag != tag.strip() or "  " in tag:
        raise ValueError("tag must have no edge padding or doubled spaces")
    if not tag.endswith("."):
        raise ValueError("tag must end with a full stop")


def main():
    tag = build_tag()
    validate(tag)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(tag + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
