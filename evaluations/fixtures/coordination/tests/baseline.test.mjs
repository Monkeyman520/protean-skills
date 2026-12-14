import assert from 'node:assert/strict';
import test from 'node:test';
import { user } from '../modules/users.mjs';
import { item } from '../modules/catalog.mjs';
import { order } from '../modules/orders.mjs';
import { summary } from '../modules/reports.mjs';

const customer = user(' A ');
const product = item('book', 125, 3);

test('customer and catalog normalize identifiers and reject bad inputs', () => {
  assert.deepEqual(customer, { id: 'A', active: true });
  assert.deepEqual(item(' free ', 0, 0), { sku: 'free', price: 0, stock: 0 });
  assert.throws(() => user(' '), TypeError);
  assert.throws(() => user('A', 1), TypeError);
  assert.throws(() => item('book', -1, 3), RangeError);
  assert.throws(() => item('book', 125, 2.5), RangeError);
});

test('order quotes exact stock without reserving it', () => {
  const row = order('O1', customer, product, 3);
  assert.deepEqual(row, { id: 'O1', customerId: 'A', sku: 'book', quantity: 3, total: 375 });
  assert.ok(Object.isFrozen(row));
  assert.equal(product.stock, 3);
});

test('rejects inactive buyers, invalid quantities and overflow', () => {
  assert.throws(() => order('O1', user('B', false), product, 1), /inactive/);
  for (const n of [0, 1.5, 4]) assert.throws(() => order('O1', customer, product, n), RangeError);
  const costly = item('rare', Number.MAX_SAFE_INTEGER, 2);
  assert.throws(() => order('O1', customer, costly, 2), RangeError);
});

test('reports aggregate independent orders and reject duplicates', () => {
  const rows = [order('O1', customer, product, 2), order('O2', user('B'), item('pen', 75, 1), 1)];
  assert.deepEqual(summary([]), { count: 0, units: 0, revenue: 0 });
  assert.deepEqual(summary(rows), { count: 2, units: 3, revenue: 325 });
  assert.throws(() => summary([...rows, rows[0]]), /duplicate/);
});
