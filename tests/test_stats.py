import pytest

from pecker_ml.stats import mean, zscores


def test_mean_of_values() -> None:
    assert mean([1.0, 2.0, 3.0, 4.0]) == 2.5


def test_mean_of_empty_sequence_raises() -> None:
    with pytest.raises(ValueError, match="empty"):
        mean([])


def test_zscores_are_centered_and_scaled() -> None:
    scores = zscores([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])
    assert scores[0] == pytest.approx(-1.5)
    assert scores[-1] == pytest.approx(2.0)
    assert sum(scores) == pytest.approx(0.0)


def test_zscores_of_constant_input_are_zero() -> None:
    assert zscores([3.0, 3.0, 3.0]) == [0.0, 0.0, 0.0]
