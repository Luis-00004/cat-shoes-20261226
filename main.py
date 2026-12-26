#!/usr/bin/env python3
"""Cat Shoes excuse entry.

Angle: the cat is not a landlord collecting rent or a party to a peace
treaty; she is a security checkpoint officer who confiscated both
shoes, then fell asleep on the evidence. The lateness is procedural:
the shoes are seized, the officer is out cold, and the human is
cleared to go nowhere until the checkpoint reopens. The joke lands in
one frame: confiscation, evidence, and a clearance that clears nothing.
"""
import os

ENTRY = (
    "I'm running late: my cat confiscated my shoes at her "
    "security checkpoint and fell asleep on the evidence, so "
    "I'm cleared to go nowhere."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
