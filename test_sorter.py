import math
import pytest

from sorter import sort


@pytest.mark.parametrize(
    "width,height,length,mass,expected",
    [
        # Standard: not bulky, not heavy
        (10, 10, 10, 1, "STANDARD"),
        (100, 99.9, 99.9, 19.99, "STANDARD"),
        # Bulky by volume
        (100, 100, 100, 1, "SPECIAL"),
        # Bulky by dimension threshold
        (150, 10, 10, 1, "SPECIAL"),
        (10, 150, 10, 1, "SPECIAL"),
        (10, 10, 150, 1, "SPECIAL"),
        # Heavy threshold
        (10, 10, 10, 20, "SPECIAL"),
        # Rejected: bulky and heavy
        (150, 150, 1, 20, "REJECTED"),
        (100, 100, 100, 20, "REJECTED"),
        # Edge: exactly below thresholds
        (99.9999, 99.9999, 99.9999, 19.9999, "STANDARD"),
        # Mixed large values
        (1_000_000, 1, 1, 0, "SPECIAL"),
    ],
)
def test_sort(width, height, length, mass, expected):
    assert sort(width, height, length, mass) == expected


def test_invalid_types():
    with pytest.raises(TypeError):
        sort("a", 1, 1, 1)
    with pytest.raises(TypeError):
        sort(1, None, 1, 1)


def test_negative_values():
    with pytest.raises(ValueError):
        sort(-1, 1, 1, 1)
    with pytest.raises(ValueError):
        sort(1, 1, 1, -0.1)


