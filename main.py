#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt: a compact, repeatable
formula for AI Shorts of 60 seconds or under — the hook template
for the first two seconds, the caption system, the retention beat
map, and the tool chain — applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept" (30 seconds, faceless),
and carried from one Short to the next in a series.

Standard library only; deterministic output.
"""

import os

FORMULA = (
    "HOOK 0-2s: 06:00 alarm+$↑; VO 'My AI farmed as I slept.' "
    "Loop 'How much?' "
    "CAPTIONS: word-by-word white, yellow $/times, lower-third. "
    "BEATS: 6s 02:00, 12s 03:30, 18s 05:00, 22s glitch, 27s payoff+Q. "
    "TOOLS: CapCut, ElevenLabs, AI clips, 9:16 30fps. "
    "SERIES: same locks, new night."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
