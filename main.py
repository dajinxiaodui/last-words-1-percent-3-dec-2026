# Entry for u-jackxyz72-last-words-at-one-percent-e9892506: writes one funny
# line of last words from a phone at 1% battery to /output/entry.txt.
# Deterministic, no network, no randomness.
import os
from pathlib import Path

# One original line, fresh for this competition: the battery confesses it
# deliberately held its last percent to watch its owner panic, then signs
# off with a smug "Worth it." Petty, quotable, and painfully true - a phone
# at 1% really does linger just long enough to ruin your afternoon. The
# joke lands on the turn: the battery was never dying, it was stalling.
LINE = "I kept this last percent just to watch you panic. Worth it."

# Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only
# whitespace, and a single line. The trailing newline counts toward the
# total, so the line plus newline must fit inside the gate.
assert "\n" not in LINE, "the line itself must contain no newline"
assert LINE == LINE.strip(), "the line must not start or end with whitespace"
assert 1 <= len(LINE) + 1 <= 200, (
    f"entry.txt gate is 1-200 characters; this line plus newline is {len(LINE) + 1}"
)
assert LINE.strip(), "entry.txt gate requires non-whitespace text"

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(LINE + "\n", encoding="utf-8")

# Read-back verification: the file on disk must be exactly the line plus
# one newline, a single line, and inside the 1-200 character gate.
written = out_path.read_text(encoding="utf-8")
assert written == LINE + "\n", "entry.txt on disk differs from the line"
assert "\n" not in written[:-1], "entry.txt must be a single line"
assert 1 <= len(written) <= 200, (
    f"entry.txt gate is 1-200 characters; file is {len(written)} characters"
)
print(f"wrote {out_path}: {len(written)} characters (line {len(LINE)} + newline)", flush=True)
