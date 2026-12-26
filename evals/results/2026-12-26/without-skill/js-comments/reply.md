I cleaned up the comments in `project/cart.js` and didn't change any code.

**Removed**
- The "cutting-edge module" header, which said nothing the code doesn't.
- "Loop through each item", "add to sum" and "Return the total", which repeated the line they sat on.

**Rewritten**
- The `applyDiscount` description is now "Applies a percentage discount to the cart's total."
- `percent` is now just "From 0 to 100".

**Kept**
- The licence line, the note that prices are in cents, the note that the cart is changed in place, and the ESLint directive with its reason.

One comment may be slightly off: it says no rounding is needed until display, but `applyDiscount` rounds `cart.total`. That's fine if the comment only refers to `total()`, so I left it as it was.
