#!/usr/bin/env python3
"""The Best Meal You Ever Had — one sentence, at most 200 characters."""

import os

LINE = "The best meal I ever had was instant noodles at 2 a.m. after a 12-hour shift, eaten standing up in a dark kitchen, because nobody was watching and the egg was perfect."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
