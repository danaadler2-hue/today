# Orders Policy

Statuses referenced below match the `orders.status` values in the database: `pending`, `shipped`, `delivered`, `cancelled`.

## 1. Delivery delay
- Order delayed 14 days or more past its order date and not delivered: **100% refund**.
- Order delayed 7-13 days: **30% refund** (or a 10% discount on the next order).
- Order delayed fewer than 7 days: no compensation.

## 2. Cancellation
- `pending` orders can be cancelled at any time: **100% refund**.
- `shipped` orders can be cancelled within 3 days of the order date: **90% refund** (10% handling fee).
- `delivered` orders cannot be cancelled; use the return rules below.

## 3. Returns
- Returns are accepted within 30 days of the order date.
- Returned items in original condition: **100% refund** of the item price.
- Opened Electronics: **80% refund** (20% restocking fee).
- Clothing and Toys returned after day 14: **50% refund**.
- Books are not returnable once opened.

## 4. Large orders
- Orders with a total over 400 require manager approval for any refund.
- Orders with a total over 600 qualify for free express shipping.

## 5. Refund processing
- Refunds are issued to the original payment method within 5 business days.
- Maximum one refund per order.
- `cancelled` orders are not eligible for any further refund.
