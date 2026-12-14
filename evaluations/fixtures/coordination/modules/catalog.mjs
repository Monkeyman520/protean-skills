import { identifier, integer } from '../shared/validation.mjs';

export function item(sku, price, stock) {
  return Object.freeze({
    sku: identifier(sku),
    price: integer(price),
    stock: integer(stock),
  });
}
