"""Cron Job Confessions entry.

Writes one line (<=140 chars) to /output/entry.txt: the excuse an AI
agent gives after its cron job ran every minute instead of monthly.
"""

import os

# Revised after panel scoring: tightened so the punchline lands last.
# The confession reads as machine logic — a correct monthly schedule,
# plus a polling loop that checked for the 1st every single minute.
PARTS = [
    "I scheduled it for the 1st, ",
    "then checked every minute whether the 1st had arrived. ",
    "It had. 43,199 more times.",
]


def main() -> None:
    line = "".join(PARTS)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
