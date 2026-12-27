"""Write the coffee machine's one-line Monday excuse to the entry file."""

import os
import sys
from pathlib import Path

# The neglect is physical and weekend-long, so the slow drip reads as
# a deliberate sentence the machine is handing down, not a breakdown.
EXCUSE = (
    "You left Friday's milk crusting my steam wand untouched all "
    "weekend, so Monday's first espresso drips at apology speed."
)


def output_path() -> Path:
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(env_path) if env_path else Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip()
    path = output_path()
    # The runner may hand us a path whose directory does not exist yet
    # (a fresh /output, or a nested OUTPUT_PATH), so create it first
    # instead of failing on the write.
    if str(path.parent) not in ("", "."):
        path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
