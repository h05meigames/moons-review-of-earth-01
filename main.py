# moons-review-of-earth-01 — "One Line: The Moon's Review of Earth"
# Python 3 stdlib-only. Writes ONE line (the Moon reviewing Earth) to
# $MAKEFUN_OUTPUT_DIR when set, else /output, else ./output (local
# fallback). NEVER writes into the repo: writing into the repo exits 1
# in the sandbox grader.
# Deterministic: the same bytes on every run. No network, no clock, no random.
#
# Gate (from the official kit competition.yaml / RULES.txt):
#   - /output/entry.txt is UTF-8 text, 1-140 characters, not only whitespace
#   - one line only, English, in the voice of the Moon reviewing Earth
#
# v1 — angle: four billion years of service (tides pulled, city lights
# watched blinking on) repaid by one species that looked up and only
# wanted a flag on the Moon. 133 characters.
#   v1 had ONE real defect, found on review after the v1 test run
#   (133 chars, byte-identical, gate OK):
#   (1) "watching your lights blink on" is a passive, second-hand
#   observation — the Moon does not watch the lights, it LIGHTS the
#   nights, and the line wastes its middle on a flat clause instead of
#   naming what the Moon itself does; (2) "only wanted a flag on me"
#   spends the sting on the word "only" and lands on "me" — the punch
#   should land on the act itself, the flag-planting, and on the
#   species LOOKING BACK, the one thing the brief calls out as the
#   Moon's own experience.
#
# REVISED v2 — fixes the defect:
#   (1) "lighting your nights" replaces the passive watching clause —
#   the Moon's own work, in three words, and it pairs with "pulling
#   your tides" as two things the Moon DOES for Earth; (2) "the
#   species that finally looked back just wanted to plant a flag"
#   keeps the Apollo flag sting, lands it on the act, and names the
#   stared-back-at moment directly. 131 characters.

import os
import sys

# The entry line — exactly as judged.
# GATE: /output/entry.txt must be UTF-8, 1-140 characters, not only whitespace.
ENTRY = (
    "Four billion years pulling your tides, lighting your nights \u2014 "
    "and the species that finally looked back just wanted to plant a flag."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    repo_root = os.path.dirname(os.path.abspath(__file__))
    out_abs = os.path.abspath(out_dir)
    # Never write the entry into the repository itself, except the
    # conventional local ./output directory (ignored by .gitignore).
    if out_abs != os.path.join(repo_root, "output") and (
        out_abs == repo_root or out_abs.startswith(repo_root + os.sep)
    ):
        print("refusing to write into the repository", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    text = ENTRY
    if not (1 <= len(text) <= 140) or not text.strip() or "\n" in text:
        print("gate failed: entry must be one line, 1-140 non-blank characters", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
