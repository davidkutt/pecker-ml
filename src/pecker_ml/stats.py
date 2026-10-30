"""Small, dependency-free statistics helpers."""

import math
from collections.abc import Sequence


def mean(values: Sequence[float]) -> float:
    """Arithmetic mean. Raises ValueError for an empty sequence."""
    if not values:
        raise ValueError("mean of an empty sequence")
    return sum(values) / len(values)


def zscores(values: Sequence[float]) -> list[float]:
    """Standard scores using the population standard deviation.

    Constant input has no spread, so every score is 0.0.
    """
    mu = mean(values)
    sd = math.sqrt(sum((value - mu) ** 2 for value in values) / len(values))
    if sd == 0:
        return [0.0 for _ in values]
    return [(value - mu) / sd for value in values]
