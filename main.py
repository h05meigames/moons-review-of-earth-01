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

import os
import sys

# The entry line — exactly as judged.
# GATE: /output/entry.txt must be UTF-8, 1-140 characters, not only whitespace.
ENTRY = (
    "Four billion years pulling your tides and watching your lights "
    "blink on, and the one species that looked up only wanted a flag on me."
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
