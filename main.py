"""Write the one-line alarm excuse to the output directory.

The line stays under the 140-character gate and is identical on
every run, so the entry is fully deterministic.
"""

import os

LINE = (
    "I dreamt I got up, showered, and commuted; "
    "my body stayed in bed as my stunt double."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line outside the 1-140 character gate")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
