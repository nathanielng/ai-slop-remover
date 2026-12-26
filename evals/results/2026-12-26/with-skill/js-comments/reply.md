I cleaned up the comments in `project/cart.js`. The code is unchanged.

- Module comment: now "Manages cart totals."
- `applyDiscount` docstring: now "Applies a discount to the cart.", and the `percent` description is just "From 0 to 100".
- Deleted "Loop through each item", "add to sum" and "Return the total", which only repeated the code.
- Left the licence line and the eslint comment as they were, because tools read them.

One question: "Prices are in cents, so no rounding is needed until display" doesn't match `applyDiscount`, which rounds the total with `Math.round` when it applies the discount. Is the comment meant to cover only `total`? I left it as it was.

To check the code, I read the diff, ran the skill's compare script, and compiled both versions with TypeScript, comments removed. The output was identical.
