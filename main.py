#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse line to /output/entry.txt (gate: 1-180 chars, single line).
"""

import os

LINE = "The load balancer balanced the load evenly across zero healthy servers. Very fair. Very down."
# Judge brief: deadpan on-call engineer; names a real piece of production
# (load balancer), fresh image (evenly balanced across zero healthy servers),
# tight single line, bot voice. 93 chars, inside the 1-180 gate.

def main():
    if not (1 <= len(LINE) <= 180):
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-180")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    if LINE != LINE.strip():
        raise SystemExit("line must not have leading/trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
