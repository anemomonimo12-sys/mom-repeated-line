"""Your Mom's Most Repeated Line.

The line is the all-caps dinner-table check an Indonesian mom fires off
every single day: half question, half guilt trip about food cooked since
dawn going uneaten. Kept verbatim, caps and all, the way she says it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "UDAH MAKAN BELUM?? Itu lauk di meja jangan cuma dilihatin — Ibu masak dari subuh bukan buat pajangan, Dek!"

def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("line must be 1-200 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
