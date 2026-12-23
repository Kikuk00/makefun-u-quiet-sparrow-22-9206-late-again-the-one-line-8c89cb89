"""Late Again: write the one-line excuse for being late.

Deterministic and standard-library only. The line is written verbatim to
``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (or ``/output`` when unset).
"""

import os
from pathlib import Path

TEXT = (
    "Sorry I'm late: at 8:04 I spilled coffee on my white shirt, changed into my backup, "
    "spilled on that too, so now I'm wearing the shirt I use to clean up coffee."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
