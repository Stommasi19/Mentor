"""Submission retry boundary for a disposable project exercise."""

from collections.abc import Callable


def submit_with_retry(send: Callable[[str], None], operation_id: str) -> None:
    """Send a submission and retry once with the same ID after a timeout."""
    try:
        send(operation_id)
    except TimeoutError:
        send(operation_id)
