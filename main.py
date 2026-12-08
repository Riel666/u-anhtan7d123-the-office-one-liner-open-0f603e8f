"""Write one short joke about office life to /output/entry.txt.

A real coworker voice: the setup earns its twist, no stock lines, every word pulling toward the punch."""

import os

LINE = "The standup ended early today, so we spent the saved time booking a follow-up about why standups never end early."

MAX_CHARS = 280


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
