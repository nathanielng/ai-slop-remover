I've cleaned up the comments and docstrings in `project/retry.py`. No code changed.

- **Reworded:** the module docstring, the first line of the `backoff` docstring and the `payload` description. They now say what the thing does, without "powerful", "robust" or "seamlessly".
- **Removed:** "Loop while we have tries left" and "Increment tries by one", which repeat the code, and "Updated to use logging as requested", which is a note about an old edit.
- **Kept:** the reason for `MAX_TRIES` with its link to #88, the TODO for Ines, the doctest, and the `type: ignore` and `noqa` markers.

Two things need your decision:

1. **The `backoff` docstring doesn't match the code.** It says the wait is capped at 60 seconds, but the code uses `min(2**attempt, 30)`. I left both alone because I can't tell which is right. Which should it be?
2. **The log message says "Seamlessly retrying after %s".** That's a string in the code, not a comment, so I didn't touch it. I'd change it to "Retrying after %s", unless something searches the logs for the current wording.
