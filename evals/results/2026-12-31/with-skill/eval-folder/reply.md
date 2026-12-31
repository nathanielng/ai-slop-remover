I edited `project/README.md` and left the other files alone.

- I cut the opening about "today's rapidly evolving landscape" and the closing line about "a robust feed checker". Neither said anything about these tests.
- I left `samples/sleep.md`, `replies/sleep.md` and `expected.json` as they were. The post is slop on purpose, the reply is a record of what the checker said, and the expected quotes have to match the post.

One question:
- "It exits with 1 if a verdict differs": does it also exit with 1 when a reply leaves out one of the expected quotes? The README says that `expected.json` lists those too.
