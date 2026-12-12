import numpy as np, pandas as pd


def forecast(series):
    rows = []
    for i in range(3, len(series) + 1):
        past = series.iloc[:i]
        for method, pred in {
            "last": past.iloc[-1],
            "mean3": past.tail(3).mean(),
            "smooth": past.ewm(alpha=0.4, adjust=False).mean().iloc[-1],
        }.items():
            errors = [abs(r["error"]) for r in rows if r["method"] == method]
            width = np.quantile(errors, 0.9, method="higher") if errors else np.nan
            actual = series.iloc[i] if i < len(series) else np.nan
            rows.append(
                dict(
                    month=past.index[-1] + pd.offsets.MonthBegin(),
                    method=method,
                    pred=pred,
                    actual=actual,
                    error=actual - pred,
                    low=np.maximum(0, pred - width),
                    high=pred + width,
                )
            )
    return pd.DataFrame(rows)


def evaluate(m):
    frames = []
    scores = []
    for target in ["usd", "pieces"]:
        f = forecast(m.set_index("month")[target])
        frames.append(f.assign(target=target))
        for method, g in f.dropna().query("month >= '2018-01-01'").groupby("method"):
            e = g.error
            scores.append(
                dict(
                    target=target,
                    method=method,
                    mae=e.abs().mean(),
                    rmse=np.sqrt((e**2).mean()),
                    bias=e.mean(),
                    wape=e.abs().sum() / g.actual.sum() if g.actual.sum() else None,
                    coverage=g.actual.between(g.low, g.high).mean(),
                )
            )
    return pd.concat(frames), pd.DataFrame(scores)
