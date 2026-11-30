"""A disposable fixture for reasoning about availability and trustworthy totals."""

from collections.abc import Callable, Iterable


def current_total(fetch_amounts: Callable[[], Iterable[int]]) -> int:
    """Return the total in cents from the supplied adapter.

    A provider failure propagates to the caller. The fixture uses an in-memory
    callable so that a check can exercise failure without network access.
    """
    return sum(fetch_amounts())
