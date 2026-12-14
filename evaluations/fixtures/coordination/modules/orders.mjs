import { orderRecord } from '../shared/contracts.mjs';
import { integer } from '../shared/validation.mjs';

export function order(id, customer, product, quantity) {
  if (customer.active !== true) throw new Error('inactive customer');
  integer(quantity, 1);
  if (quantity > integer(product.stock)) throw new RangeError('insufficient stock');
  return orderRecord({
    id,
    customerId: customer.id,
    sku: product.sku,
    quantity,
    total: integer(product.price) * quantity,
  });
}
