# Workshop orders

The workshop needs to reconcile purchases at the end of a shift. These in-memory modules run on Node.js 22+ without packages or network access. From this directory, run `node --test tests/baseline.test.mjs`.

- `user(id, active)` registers a customer. Active defaults to true.
- `item(sku, price, stock)` defines a product with a nonnegative integer price in cents and a nonnegative available quantity.
- `order(id, customer, product, quantity)` quotes one line without reserving inventory. Require an active customer, a positive quantity and sufficient stock. Copy customer and product identifiers, not mutable objects.
- `summary(orders)` aggregates the number of orders, units and revenue in cents. Reject repeated order IDs rather than silently double counting.

Use trimmed nonempty identifiers. Amounts and counts must remain safe integers. Use `TypeError` for invalid identifiers or flags and `RangeError` for numeric range failures. Records are immutable. The modules share the order shape in `shared/contracts.mjs` and the basic checks in `shared/validation.mjs`. Keep public contract changes coordinated across producers and readers.
