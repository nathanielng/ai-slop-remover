```
fix: reject dates that do not exist

Dates such as 2024-02-30 were accepted and turned into 1 March. They are
now rejected with an error.

BREAKING CHANGE: parse_date raises ValueError on dates that do not exist.

Fixes #212
Signed-off-by: Priya N <priya@example.org>
```

I made the subject say what the commit does, and cut the first and last sentences of the body because they only praised the change. The breaking change note, issue reference and sign-off are as you wrote them. I have not amended any commit.
