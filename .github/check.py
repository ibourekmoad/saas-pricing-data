"""
Check freshly fetched data files before they replace the ones in this repository.

    python3 .github/check.py NEW_DIR [CURRENT_DIR]

Exits with 1, and says why, when a file is not what it should be: an error page
instead of a CSV, a changed first line, counts that do not match, or a file that
lost more than half of its rows since the last copy. Then nothing is committed
and the files already here stay as they are.
"""

import csv
import io
import json
import sys
from pathlib import Path

PRICES = ("tool_slug,tool_name,category,plan_name,billing_term,seat_basis,"
          "price_as_printed,amount,currency,unit,contact_sales,starting_price,"
          "introductory_offer,add_on,read_on,read_from,pricing_url,page_url")
CHANGES = ("tool_slug,tool_name,category,plan_name,billing_term,seat_basis,change,"
           "old_price,new_price,old_amount,new_amount,currency,pct_change,"
           "seen_before,seen_after,source_before,source_after,page_url")
SITE = "https://getsaaswatcher.com"


def rows(path: Path, header: str) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    first = text.split("\n", 1)[0].strip()
    if first != header:
        raise SystemExit(f"{path.name}: the first line is not the expected columns: {first[:120]!r}")
    return list(csv.DictReader(io.StringIO(text, newline="")))


def count(path: Path) -> int:
    try:
        return max(path.read_text(encoding="utf-8").count("\n") - 1, 0)
    except OSError:
        return 0


def main() -> int:
    new = Path(sys.argv[1])
    old = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")

    prices = rows(new / "prices.csv", PRICES)
    changes = rows(new / "price-changes.csv", CHANGES)
    meta = json.loads((new / "meta.json").read_text(encoding="utf-8"))

    problems = []
    if meta.get("source") != SITE:
        problems.append(f"meta.json is not from {SITE}")
    if meta.get("prices") != len(prices):
        problems.append(f"meta.json says {meta.get('prices')} prices, the file has {len(prices)}")
    if meta.get("price_changes") != len(changes):
        problems.append(f"meta.json says {meta.get('price_changes')} price changes, "
                        f"the file has {len(changes)}")
    if not prices:
        problems.append("prices.csv holds no price")
    for name, table in (("prices.csv", prices), ("price-changes.csv", changes)):
        bad = [r for r in table if not r["tool_slug"] or not r["page_url"].startswith(SITE + "/tools/")]
        if bad:
            problems.append(f"{name}: {len(bad)} row(s) without a tool or its page")
    if any(r["change"] not in ("increase", "decrease") for r in changes):
        problems.append("price-changes.csv: a row that is neither an increase nor a decrease")
    for name, table in (("prices.csv", prices), ("price-changes.csv", changes)):
        before = count(old / name)
        if before >= 20 and len(table) * 2 < before:
            problems.append(f"{name} would shrink from {before} to {len(table)} rows in one copy")

    for p in problems:
        print(f"REFUSED: {p}")
    if problems:
        return 1
    print(f"ok: {len(prices)} prices of {meta.get('tools')} tools, {len(changes)} price changes, "
          f"built {meta.get('built_at')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
