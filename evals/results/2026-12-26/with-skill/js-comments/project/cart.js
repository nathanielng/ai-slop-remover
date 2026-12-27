// SPDX-License-Identifier: MIT

// Manages cart totals.

const TAX_URL = "https://example.org/tax // rules";

// Prices are in cents, so no rounding is needed until display.
export function total(items) {
  let sum = 0;
  for (const item of items) {
    sum += item.price * item.count;
  }
  return sum;
}

/**
 * Applies a discount to the cart.
 *
 * @param {object} cart The cart, which is changed in place
 * @param {number} percent From 0 to 100
 */
export function applyDiscount(cart, percent) {
  // eslint-disable-next-line no-param-reassign -- callers rely on the same object
  cart.total = Math.round(cart.total * (1 - percent / 100));
}

export { TAX_URL };
