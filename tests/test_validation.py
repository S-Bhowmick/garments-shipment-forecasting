import pandas as pd
from src.validation import alerts, paired


def test_identical_models():
    x = pd.DataFrame(
        dict(seller=["x", "x", "y"], risk=[0.1, 0.15, 0.2], late=[0, 1, 0])
    )
    x["challenger"] = x.risk
    assert list(paired(x, 20)) == [0, 0]
    a = alerts(x)
    assert (a.hits + a.missed == 1).all()
    assert (a[a.cutoff == 0.15].alerts == 2).all()
