"""Write the one-line fridge-at-midnight entry to ENTRY_OUT."""

import os

LINE = (
    "At midnight I opened the fridge, found one pickle, two olives, "
    "and a cheese slice, and promoted them to 'small plates,' because "
    "at 12:07 a.m. dignity is mostly plating."
)


def main():
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
