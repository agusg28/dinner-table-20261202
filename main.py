"""The Dinner Table Argument Line -- make.fun entry.

Writes a single unpopular food opinion (1-180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: one sentence sharp enough to start
an argument at any dinner table.
"""
import os

LINE = "If you need ketchup to finish your steak, order the chicken next time and stop insulting the cow."

assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify the write by reading back: the file must hold exactly the
    # intended line, a single line with no trailing newline.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
