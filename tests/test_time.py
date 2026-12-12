import pandas as pd
from src.monthly import forecast
from src.orders import split, cols


def test_future():
    y = pd.Series(range(15), index=pd.date_range("2017-01-01", periods=15, freq="MS"))
    a = forecast(y)
    y.iloc[-1] = 900
    b = forecast(y)
    pd.testing.assert_frame_equal(
        a.iloc[:-3][["pred", "low", "high"]], b.iloc[:-3][["pred", "low", "high"]]
    )
    assert a.iloc[1].pred == 1


def test_late_arriving_label():
    f = pd.DataFrame(
        dict(
            id=[1],
            pieces=[1],
            approved=[pd.Timestamp("2017-08-01")],
            sent=[pd.Timestamp("2018-01-02")],
            due=[pd.Timestamp("2017-08-11")],
        )
    )
    assert all(x.empty for x in split(f))
    assert not set(cols) & {"duration", "sent", "late", "status"}
