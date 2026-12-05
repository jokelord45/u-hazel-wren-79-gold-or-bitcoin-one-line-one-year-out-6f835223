"""Write one line answering: gold or Bitcoin, better store of value a year out?

Reads no input, uses no network. Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = "Bitcoin: its 21M cap means no one can dilute holders, while gold still adds ~3,000 tonnes a year \u2014 volatility is the price of scarcity."


def main() -> None:
    text = LINE.strip() + "\n"
    if "\n" in text.strip():
        raise SystemExit("line must be a single line")
    if not (1 <= len(text.strip()) <= 140):
        raise SystemExit(f"line is {len(text.strip())} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("line is only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text.strip())} chars)")


if __name__ == "__main__":
    main()
