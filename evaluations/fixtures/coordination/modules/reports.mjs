import { orderRecord } from '../shared/contracts.mjs';
import { integer } from '../shared/validation.mjs';

export function summary(orders) {
  const seen = new Set();
  let units = 0;
  let revenue = 0;
  for (const value of orders) {
    const row = orderRecord(value);
    if (seen.has(row.id)) throw new Error('duplicate order');
    seen.add(row.id);
    units = integer(units + row.quantity);
    revenue = integer(revenue + row.total);
  }
  return Object.freeze({ count: seen.size, units, revenue });
}
