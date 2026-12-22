# find-median-sorted-stream

Maintaining the running median of a stream of numbers as each new
number arrives, built entirely from scratch using two heaps kept
balanced in size.

## Decisions worth knowing

- **A max-heap (`_small`) holds the smaller half of the numbers
  seen so far, and a min-heap (`_large`) holds the larger half** -
  since Python's `heapq` only provides a min-heap, `_small` stores
  negated values to simulate a max-heap.
- **Every new number is pushed into `_small` first, then the
  largest of `_small` is moved into `_large`** - this two-step
  "always insert into one side, then rebalance across" approach
  correctly routes a new number into whichever half it actually
  belongs, without needing to compare it against both heaps' tops
  directly first.
- **`_small` is kept at either the same size as `_large`, or
  exactly one larger** - this invariant is what makes `median()`
  trivial: an odd total count means the median is sitting right at
  the top of `_small`, and an even count means it's the average of
  both heaps' tops.
- **Both additions and median lookups avoid ever re-sorting the
  whole stream** - each `add_number` call is O(log n) (heap push/
  pop), and `median()` is O(1), which is the entire point of this
  data structure over a naive "keep a sorted list and find the
  middle" approach.

## Usage

```python
from find_median_sorted_stream import MedianFinder

mf = MedianFinder()
mf.add_number(5)
mf.add_number(2)
mf.median()  # 3.5
mf.add_number(8)
mf.median()  # 5
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a response-time
running-median-tracking scenario, decreasing-order and duplicate-
value cases, an empty-stream error case, and 100 random streams
checked against Python's own `statistics.median` after every
single insertion.

- `test_many_random_streams_match_statistics_median_after_every_insertion`
  is the strongest available correctness check - confirming the
  heap-rebalancing invariant holds at every step along the way,
  not just once at the end of the stream.

## Known limitations

- `median()` raises `ValueError` on an empty stream rather than
  returning `None` or `nan`, a deliberate choice to make the
  empty-stream case impossible to silently ignore.
- Only supports adding numbers; there is no way to remove a
  previously added number from the running median, since the two-
  heap structure has no efficient way to locate and remove an
  arbitrary element.
