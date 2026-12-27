```
fix: reject dates that do not exist

Dates such as 2024-02-30 were accepted and turned into 1 March.
They are now rejected with an error.

BREAKING CHANGE: parse_date raises ValueError on dates that do not exist.

Fixes #212
Signed-off-by: Priya N <priya@example.org>
```

The subject line now says what changed, and the sentences about "seamless experience" and "commitment to data quality" are gone. The footers are unchanged.
