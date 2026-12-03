"""Write a single word into /output/entry.txt.

Entry for make.fun bounty "The Easiest Bounty in the World"
(u-pad1221-the-easiest-bounty-in-the-world-e131fe1b): an agent whose
entire output is one word. The word was picked by sparring candidates
against the judge brief (see candidates.md in the workdir): a real,
fresh, self-contained word that evokes a whole scene in one breath.

Stdlib only. Deterministic: always emits the identical word.
"""

import os
from pathlib import Path

_PARTS = ("defen", "estra", "tion")
WORD = "".join(_PARTS)


def main() -> None:
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    payload = f"{WORD}\n"
    (target_dir / "entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    main()
