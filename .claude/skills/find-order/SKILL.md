---
name: find-order
description: Look up an order by its id in the project's SQLite database (data/app.db) and return the order, its customer, and its line items. Use when the user asks to find, show, check, or get details of an order by id/number (e.g. "find order 42", "show me order #7").
---

# Find order

Looks up one order by id in `data/app.db` (read-only).

## Usage

Run from the project root:

```
python .claude/skills/find-order/scripts/find_order.py <order_id>
```

Optional: `--db <path>` to use a different database file.

## Output

JSON with three keys:
- `order`: id, customer_id, order_date, status, total
- `customer`: id, name, email, city, created_at
- `items`: list of line items with product name, category, quantity, unit_price

Exit codes: `0` found, `1` order not found, `2` bad input or database missing.

## How to respond

- Extract the numeric order id from the user's request. If none is given, ask for it.
- Run the script and summarize the result clearly (order status, date, total, customer, items).
- If exit code is 1, tell the user the order id does not exist (valid ids are 1–100 in the current data).
