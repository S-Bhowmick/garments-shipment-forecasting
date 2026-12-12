import json, pytest
from src.checks import settings


@pytest.mark.parametrize(
    "key,value",
    [
        ("snapshot", "2017-12-31"),
        ("snapshot", "2018-08-01"),
        ("target", -1),
        ("brl_per_usd", 0),
        ("threshold", 1.2),
        ("urgency", float("nan")),
    ],
)
def test_guard(key, value):
    cfg = json.load(open("configs/plan.json"))
    cfg[key] = value
    with pytest.raises(ValueError):
        settings(cfg)
