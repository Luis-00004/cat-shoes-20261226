#!/usr/bin/env python3
"""Cat Shoes excuse entry.

Angle: the cat is not a landlord collecting rent or a party to a peace
treaty; it is an airport security checkpoint officer who has parked
itself on both shoes and flagged the left sneaker for a second
screening. The lateness is procedural: nobody leaves the checkpoint
until the screening clears, and the officer is asleep on the evidence.
The joke lands in one frame: both shoes occupied, one sneaker flagged,
and the human stuck in line behind a cat who outranks them.
"""
import os

ENTRY = (
    "Sorry I'm late — my cat is sitting on both shoes running "
    "airport security, and my left sneaker just got flagged for a "
    "second screening."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
