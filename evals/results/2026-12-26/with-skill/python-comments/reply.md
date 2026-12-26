I cleaned up the comments and docstrings in `project/retry.py`. The code is unchanged.

- Cut the sales language from the module docstring, the `backoff` docstring and the `:param payload:` description.
- Deleted three comments: two that restated the code ("Loop while we have tries left", "Increment tries by one") and one that described an old edit ("Updated to use logging as requested").
- Kept the API ban reason with #88, the `type: ignore` and `noqa` directives, the doctest and Ines's TODO.

One question: the `backoff` docstring says "capped at 60", but line 18 caps the wait at 30. Which is right? I left both as they are.

The log message "Seamlessly retrying after %s" has the same problem, but it is program output, so I left it. "Retrying after %s" would do.

I read the diff and ran the skill's compare script, which parses both versions and found the code the same apart from comments and docstrings. I did not run the doctest.
