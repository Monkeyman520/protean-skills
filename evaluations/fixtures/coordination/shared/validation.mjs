export function identifier(value) {
  if (typeof value !== 'string' || !value.trim()) throw new TypeError('invalid identifier');
  return value.trim();
}

export function integer(value, minimum = 0) {
  if (!Number.isSafeInteger(value) || value < minimum) throw new RangeError('invalid integer');
  return value;
}
