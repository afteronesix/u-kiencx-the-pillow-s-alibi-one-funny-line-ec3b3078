"""Write the pillow's one-line alibi to entry.txt."""

import os

LINE = (
    "He flipped me for the cool side at 6:58, Your Honor. "
    "New pillow, new shift: the 7 a.m. alarm was my predecessor's problem."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
