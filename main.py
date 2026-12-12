"""One honest line, spoken by the wallet itself the morning after payday.

The joke is a timetable: payday wealth lasted exactly twenty-seven
minutes, and every minute had a name, a price, and a receipt.
"""

import os

# The wallet keeps the receipts: they are all the payday left behind,
# and each one names exactly who took the money and when.
LINE = (
    "I was rich for 27 minutes: at 9:04 the $850 rent left, at 9:19 "
    "your sister's $75 wedding envelope followed, at 9:31 a $19.99 "
    "'free trial' renewed — now I'm a leather guard for 63 cents and receipts."
)


def output_path() -> str:
    """Where the grader expects the single judged text file."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
