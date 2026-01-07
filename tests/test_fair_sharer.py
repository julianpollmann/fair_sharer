import pytest
from ex6.fair_sharer import fair_sharer


def test_fair_sharer_basic_examples():
    assert fair_sharer([0, 1000, 800, 0], 1) == [100.0, 800.0, 900.0, 0.0]
    assert fair_sharer([0, 1000, 800, 0], 2) == [100.0, 890.0, 720.0, 90.0]


def test_fair_sharer_conserves_sum():
    values = [10, 20, 30, 40]
    result = fair_sharer(values, 5)

    assert sum(result) == sum(values)
