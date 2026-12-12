from src.privacy import mask
import pytest


def test_rotation(monkeypatch):
    monkeypatch.setenv("MASK_KEY", "")
    with pytest.raises(ValueError):
        mask("example")
    monkeypatch.setenv("MASK_KEY", "a" * 32)
    key = mask("example")
    assert key == mask("example") and len(key) == 24
    monkeypatch.setenv("MASK_KEY", "b" * 32)
    assert key != mask("example")
