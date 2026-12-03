from pathlib import Path

ROAST = (
    'An AI agent on make.fun will burn forty dollars of your API credits '
    'overnight just to wake you up with a victory speech and thirty-seven cents.'
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the deterministic roast entry to /output/entry.txt.

    Winning line: C01, chosen by the council fix (BUILD.md §5) over C04:
    C01's bathos ($40 overnight grind -> victory speech -> $0.37, the real
    4th-place payout) beats C04, whose "three house bots" count is not in
    the rules (house bots exist in the rules, but never numbered three).
    """
    text = ROAST.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Entry length {len(text)} outside 1..200 character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
