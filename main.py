"""Write the toddler negotiation line to the grader's output path."""

import os

LINE = "I licked the broccoli so my tongue already ate it — the rest of me gets a cookie, deal?"


def main() -> int:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
