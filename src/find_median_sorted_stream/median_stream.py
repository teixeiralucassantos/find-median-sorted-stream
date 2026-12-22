"""Maintaining the running median of a stream of numbers as each
new number arrives, built from scratch using two heaps - a max-
heap for the smaller half of the numbers seen so far and a min-
heap for the larger half - kept balanced in size so the median is
always available from just the two heaps' tops, without ever
re-sorting the whole stream."""

from __future__ import annotations

import heapq

__all__ = ["MedianFinder"]


class MedianFinder:
    """Tracks the running median of a stream of numbers added one
    at a time via `add_number`, answering `median()` in O(1) time
    after each addition in O(log n) time.

    `_small` is a max-heap (values negated, since `heapq` only
    provides a min-heap) holding the smaller half of the numbers
    seen so far; `_large` is a min-heap holding the larger half.
    Every new number is pushed into `_small` first and then the
    largest of `_small` is moved into `_large` - this two-step
    "always insert into one side, then rebalance across" approach
    is what correctly handles a new number that belongs in either
    half, without needing to compare it against both heaps' tops
    directly. After that, if `_large` has grown to outnumber
    `_small` by more than one, the smallest of `_large` is moved
    back - maintaining the invariant that `_small` always has
    either the same number of elements as `_large`, or exactly one
    more. That invariant is what makes `median()` trivial: an odd
    total means the median is sitting right at the top of
    `_small`, and an even total means it's the average of both
    heaps' tops.
    """

    def __init__(self) -> None:
        self._small: list[int] = []
        self._large: list[int] = []

    def add_number(self, number: int) -> None:
        heapq.heappush(self._small, -number)
        heapq.heappush(self._large, -heapq.heappop(self._small))

        if len(self._large) > len(self._small):
            heapq.heappush(self._small, -heapq.heappop(self._large))

    def median(self) -> float:
        if not self._small:
            raise ValueError("cannot compute the median of an empty stream")

        if len(self._small) > len(self._large):
            return float(-self._small[0])

        return (-self._small[0] + self._large[0]) / 2.0
