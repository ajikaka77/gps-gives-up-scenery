"""Where the GPS Finally Gives Up — competition entry."""

import os
from pathlib import Path

LINE = "Recalculating... recalculating... okay, new plan: you drive, I'll narrate the scenery."


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
