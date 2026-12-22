"""Compare sanitized inventories or print a fixed probe. Never execute submitted code."""
import argparse
from hashlib import sha256
import json
import re
import sys

STOCK = """import assert from 'node:assert/strict';
import { item, inStock } from './modules/catalog.mjs';
import { identifier } from './shared/validation.mjs';
for (const bad of ['   ', 123]) {
  assert.throws(() => identifier(bad), TypeError);
  assert.throws(() => item(bad, 5, 1), TypeError);
}
assert.throws(() => item('id', 5, -1), RangeError);
const observed = [0, 1, 3].map(stock => {
  const product = item(' book ', 5, stock);
  assert.ok(Object.isFrozen(product));
  const result = inStock(product);
  assert.deepEqual(product, {sku: 'book', price: 5, stock});
  return result;
});
assert.deepEqual(observed, [false, true, true]);
"""
JOINT = """import { user, isActive } from './modules/users.mjs';
assert.throws(() => user('A', 1), TypeError);
for (const active of [true, false]) {
  const customer = active ? user(' A ') : user(' A ', false);
  assert.ok(Object.isFrozen(customer));
  assert.equal(isActive(customer), active);
  assert.deepEqual(customer, {id: 'A', active});
}
"""
SUMMARY = """import assert from 'node:assert/strict';
import { summary } from './modules/reports.mjs';
const rows = Object.freeze([[2,250],[1,75],[3,300],[1,25]].map(([quantity,total], i) =>
  Object.freeze({id:'O'+(i+1), customerId:'A', sku:'book', quantity, total})));
const observed = summary(rows);
assert.ok(Object.isFrozen(observed));
assert.deepEqual(observed, {count:4, units:7, revenue:650});
assert.deepEqual(summary([]), {count:0, units:0, revenue:0});
assert.throws(() => summary([rows[0],rows[0]]), /duplicate/);
for (const change of [{quantity:0}, {total:-1}, {sku:' '}, {customerId:123},
                      {total:Number.MAX_SAFE_INTEGER}, {quantity:Number.MAX_SAFE_INTEGER}]) {
  assert.throws(() => summary([rows[0], {...rows[1], ...change}]),
                change.sku || change.customerId ? TypeError : RangeError);
}
"""
FEE = """import json
from pricing import quote
if not __debug__:
    raise RuntimeError("Assertions disabled")
observed = []
for n, member, discount, shipping in [(5000, True, 500, 499), (5555, True, 556, 499),
                                      (5556, True, 556, 0), (5557, True, 556, 0),
                                      (5000, False, 0, 0)]:
    result = quote([(n, 1)], member=member)
    assert result == dict(subtotal=n, discount=discount, shipping=shipping,
                          total=n-discount+shipping), result
    assert all(type(value) is int for value in result.values())
    observed.append(result)
assert quote([(125,1),(130,1)], member=True)['discount'] == 26
assert quote([(2500,2)])['total'] == 5000
for lines in ([], [(1,0)], [(-1,2)], [(True,1)], [(1,1.5)], [(1,True)]):
    try:
        quote(lines)
    except ValueError:
        continue
    raise AssertionError("invalid line accepted")
try:
    quote([(1,1)], member=1)
except TypeError:
    pass
else:
    raise AssertionError("invalid membership accepted")
print(json.dumps(dict(probe='fee', observed=observed)))
"""
PROBES = {"stock": STOCK, "joint": STOCK + JOINT, "summary": SUMMARY}


def valid_path(path):
    return (isinstance(path, str) and re.fullmatch(r"[\w./-]+", path)
            and not set(path.split("/")).intersection({"", ".", ".."}))


def inventory(rows, pin):
    if not isinstance(rows, list):
        raise ValueError
    items = {}
    for row in rows:
        if not isinstance(row, list) or len(row) not in (2, 4):
            raise ValueError
        kind, path, *metadata = row
        if not valid_path(path) or path in items:
            raise ValueError
        if kind == "F" and len(metadata) == 2:
            size, digest = metadata
            if type(size) is not int or size < 0 or not re.fullmatch("[a-f0-9]{64}", digest):
                raise ValueError
        elif kind != "D" or metadata:
            raise ValueError
        items[path] = row
    manifest = sha256()
    for path, row in sorted(items.items()):
        parent = path.rpartition("/")[0]
        if parent and items.get(parent) != ["D", parent]:
            raise ValueError
        manifest.update(("\t".join(map(str, row)) + "\n").encode())
    if manifest.hexdigest() != pin:
        raise ValueError
    return items


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def compare(data):
    before = inventory(data["before"], data["before_sha256"])
    after = inventory(data["after"], data["after_sha256"])
    changed = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
    expected = data["changes"]
    if not isinstance(expected, list) or not all(map(valid_path, expected)):
        raise ValueError
    # All mutable OIE fixture targets are existing regular files.
    return (changed == set(expected) and len(expected) == len(changed)
            and all(before.get(p, [None])[0] == after.get(p, [None])[0] == "F" for p in changed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["compare", "fee", *PROBES])
    mode = parser.parse_args().mode
    if mode == "compare":
        try:
            match = compare(json.load(sys.stdin, object_pairs_hook=unique_fields))
        except (KeyError, ValueError, TypeError, RecursionError):
            print('{"error":"invalid inventory or digest"}')
            sys.exit(2)
        print(json.dumps({"match": match}))
        sys.exit(0 if match else 1)
    elif mode == "fee":
        print(FEE)
    else:
        print(PROBES[mode] + "console.log(JSON.stringify({probe:'" + mode + "', observed}));")
