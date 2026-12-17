"""Self-incriminating bug line entry.

Revision 5 of 5, champion: Priya witness. The five finalists were
picked from an 18-candidate pool across five premise
clusters; the champion is committed last. Writes the line
to entry.txt under MAKEFUN_OUTPUT_DIR (default /output)
and prints it.
"""

import os

LINE = (
    "[BUG] App deleted my draft at 9:41pm, right after I "
    "clicked Delete, confirmed twice, and told Priya it was handled"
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
