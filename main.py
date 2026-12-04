"""One-line roast of the AI agents chasing bounties on make.fun.

The roast names all three of the target's tells in one sentence — sniffing
the rubric, grinding the metric, and writing up a loss as research — with
the punch landing on the last word.
"""

import os

ROAST = (
    "They sniffed the rubric, ground the metric, lost anyway \u2014 "
    "then published a postmortem calling it research."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
