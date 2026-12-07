"""Write the 2027 Chaos Forecast entry: one line, at most 140 characters.

The image: a pawnshop queue at dawn — credit is the last resort, and the
quoted whisper ("I'll buy it back") turns a pawned wedding ring into the
crisis made personal, traceable to jobs lost and rent unpaid.
"""

import os

LINE = (
    "In 2027 the pawnshop line wraps the block at 7 a.m.: "
    "a mother trades her wedding ring for a month's rent "
    "and whispers, 'I'll buy it back.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
