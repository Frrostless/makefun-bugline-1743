"""Self-incriminating bug line entry.

Revision 1 of 5: warning dialog. The five finalists were
picked from an 18-candidate pool across five premise
clusters; the champion is committed last. Writes the line
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "App keeps asking \"Are you sure?\" like it doesn't "
    "trust me — I've clicked Yes 6 times since Tuesday"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
