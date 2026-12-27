"""Retry helper."""

import logging
import time

from client import send  # type: ignore[attr-defined]

# Kept at 3 because the API bans clients after 4 failures (see #88)
MAX_TRIES = 3


def backoff(attempt: int) -> int:
    """Return the wait in seconds, capped at 60.

    >>> backoff(2)
    4
    """
    return min(2**attempt, 30)


def send_with_retry(payload: dict) -> bool:
    """Send the payload, retrying on failure.

    :param payload: the data to send
    :returns: True if one of the tries worked
    """
    tries = 0
    while tries < MAX_TRIES:
        try:
            send(payload)
            return True
        except Exception as error:  # noqa: BLE001
            logging.info("Seamlessly retrying after %s", error)
            time.sleep(backoff(tries))
        tries += 1
    # TODO(ines): raise here once callers handle it
    return False
