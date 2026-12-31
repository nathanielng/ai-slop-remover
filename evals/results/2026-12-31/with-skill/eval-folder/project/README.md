# Feed checker tests

This folder holds the posts that we test the feed checker on.

Each file in `samples/` is one post. `expected.json` says which verdict it should get and which words the reply has to quote. `replies/` holds what the checker said on 3 March.

Run `node check.js` after you change the checker. It exits with 1 if a verdict differs — read the reply before you change the test.
