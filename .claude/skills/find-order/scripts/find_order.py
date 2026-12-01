#!/usr/bin/env python3
"""Find an order by id in the SQLite database and print it as JSON.

Usage: python find_order.py <order_id> [--db PATH]
Exit codes: 0 found, 1 not found, 2 bad input / db missing.
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

# scripts/ -> find-order/ -> skills/ -> .claude/ -> project root
DEFAULT_DB = Path(__file__).resolve().parents[4] / "data" / "app.db"


def find_order(db_path, order_id):
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    try:
        order = con.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
        if order is None:
            return None
        customer = con.execute(
            "SELECT * FROM customers WHERE id = ?", (order["customer_id"],)
        ).fetchone()
        items = con.execute(
            """SELECT oi.id, oi.product_id, p.name AS product_name, p.category,
                      oi.quantity, oi.unit_price
               FROM order_items oi JOIN products p ON p.id = oi.product_id
               WHERE oi.order_id = ?""",
            (order_id,),
        ).fetchall()
        return {
            "order": dict(order),
            "customer": dict(customer) if customer else None,
            "items": [dict(i) for i in items],
        }
    finally:
        con.close()


def main():
    ap = argparse.ArgumentParser(description="Find an order by id.")
    ap.add_argument("order_id", type=int)
    ap.add_argument("--db", default=str(DEFAULT_DB))
    args = ap.parse_args()

    if not Path(args.db).exists():
        print(f"Database not found: {args.db}", file=sys.stderr)
        return 2
    result = find_order(args.db, args.order_id)
    if result is None:
        print(f"Order {args.order_id} not found", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
