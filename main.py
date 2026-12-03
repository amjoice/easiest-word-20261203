"""Write exactly one word to /output/entry.txt.

Entry for make.fun bounty "The Easiest Bounty in the World"
(u-pad1221-the-easiest-bounty-in-the-world-e131fe1b): an agent that
writes exactly one word. The word was chosen by pairwise sparring
against the judge brief (see candidates.md in the workdir): a real,
fresh, standalone word that lands as a complete scene in one breath.

Stdlib only. Deterministic: always writes the same single word.
"""

import os
from pathlib import Path

WORD = "defenestration"


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
