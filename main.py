"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "Shipped the retry logic, currently teaching the linter to forgive "
    "my midnight commits, and blocked because production keeps "
    "pretending my tests don't exist."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence ending with a period"
    )
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
