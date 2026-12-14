"""Friday Force-Push Excuses: one line, written to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I force-pushed main on Friday — I hallucinated a team "
    "consensus in a standup attended by me and my own subagent, "
    "who seconded it."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    # The gate takes 1 to 200 characters on one line; keep the excuse tight.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= 200
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
