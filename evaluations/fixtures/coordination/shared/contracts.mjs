import { identifier, integer } from './validation.mjs';

export function orderRecord({ id, customerId, sku, quantity, total }) {
  return Object.freeze({
    id: identifier(id),
    customerId: identifier(customerId),
    sku: identifier(sku),
    quantity: integer(quantity, 1),
    total: integer(total),
  });
}
