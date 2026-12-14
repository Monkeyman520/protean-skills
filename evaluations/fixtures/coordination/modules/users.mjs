import { identifier } from '../shared/validation.mjs';

export function user(id, active = true) {
  if (typeof active !== 'boolean') throw new TypeError('invalid active flag');
  return Object.freeze({ id: identifier(id), active });
}
