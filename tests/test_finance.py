from src.checks import progress, remaining
from src.risk import achievement, expected_partial
import pytest


def test_partial():
    assert expected_partial(remaining(10, 3, 2), 12, 0.5, 0.8) == 24
    assert remaining(8, 0, 8) == 0
    assert expected_partial(8, 0, 1, 1) == 0


def test_target():
    assert achievement(1, 0) is None
    assert achievement(10, 5) == 2


def test_invalid():
    with pytest.raises(ValueError):
        remaining(2, 2, 1)
    with pytest.raises(ValueError):
        progress(1.2)
    with pytest.raises(ValueError):
        expected_partial(8, 1, 1, 2)
    assert progress(None) is None
