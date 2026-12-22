import random
import statistics

import pytest

from find_median_sorted_stream import MedianFinder


class TestMedianFinder:
    def test_a_single_number(self):
        mf = MedianFinder()
        mf.add_number(5)
        assert mf.median() == 5

    def test_the_median_updates_between_odd_and_even_counts(self):
        mf = MedianFinder()
        mf.add_number(5)
        mf.add_number(2)
        assert mf.median() == 3.5
        mf.add_number(8)
        assert mf.median() == 5

    def test_numbers_arriving_in_decreasing_order(self):
        mf = MedianFinder()
        for n in [10, 9, 8, 7, 6]:
            mf.add_number(n)
        assert mf.median() == 8

    def test_duplicate_values(self):
        mf = MedianFinder()
        for n in [4, 4, 4, 4]:
            mf.add_number(n)
        assert mf.median() == 4

    def test_an_empty_stream_raises(self):
        with pytest.raises(ValueError):
            MedianFinder().median()


class TestRandomStressAgainstPythonsStatisticsModule:
    def test_many_random_streams_match_statistics_median_after_every_insertion(self):
        """The core correctness property: after every single
        number added to the stream, this incrementally-maintained
        two-heap median must exactly match Python's own
        `statistics.median` recomputed from scratch on the full
        list so far - confirming the heap-rebalancing invariant
        holds at every step, not just at the end."""
        rng = random.Random(1)
        for _ in range(100):
            mf = MedianFinder()
            numbers = []
            for _ in range(rng.randint(1, 30)):
                n = rng.randint(0, 1000)
                numbers.append(n)
                mf.add_number(n)
                assert mf.median() == pytest.approx(statistics.median(numbers))
