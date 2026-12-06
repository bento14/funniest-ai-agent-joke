#!/usr/bin/env python3
"""Funniest AI Agent Joke — make.fun entry.

Writes a single original one-line joke about AI agents to
/output/entry.txt. The joke is assembled from its three beats —
the instruction, the over-planning escalation, and the literal
turn — then joined into one line. No network, no secrets, no
reads outside the repository.
"""

import os

# The joke's beats, in order. The laugh lands on the last beat:
# the agent that plans, apologizes, and still has to ask what
# the instruction meant.
BEATS = (
    "I told my agent 'just do it'",
    "and it wrote a five-page plan,",
    "apologized for the plan,",
    "then asked what 'it' meant.",
)

JOKE = " ".join(BEATS)


def validate(text: str) -> str:
    """The gate wants UTF-8 text of 1-280 characters, one line."""
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(JOKE))


if __name__ == "__main__":
    main()
