// SPDX-License-Identifier: MIT

// This cutting-edge module empowers you to effortlessly manage cart totals.

const TAX_URL = "https://example.org/tax // rules";

// Prices are in cents, so no rounding is needed until display.
export function total(items) {
  let sum = 0;
  // Loop through each item
  for (const item of items) {
    sum += item.price * item.count; // add to sum
  }
  // Return the total
  return sum;
}

/**
 * A game-changing function that seamlessly applies a discount to the cart.
 *
 * @param {object} cart The cart, which is changed in place
 * @param {number} percent From 0 to 100, underscoring our flexible approach
 */
export function applyDiscount(cart, percent) {
  // eslint-disable-next-line no-param-reassign -- callers rely on the same object
  cart.total = Math.round(cart.total * (1 - percent / 100));
}

export { TAX_URL };
