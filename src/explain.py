import numpy as np, pandas as pd
from src.orders import cols


def explain(model, scale, x):
    z = model[0].transform(x[cols])
    impact = z * model[1].coef_[0] * scale.coef_[0, 0]
    base = model[1].intercept_[0] * scale.coef_[0, 0] + scale.intercept_[0]
    return pd.DataFrame(impact, columns=cols, index=x.index), base


def importance(x, predict):
    rng = np.random.default_rng(42)
    loss = lambda a: np.mean((x.late - predict(a)) ** 2)
    original = loss(x)
    return pd.Series(
        {
            c: np.mean(
                [loss(x.assign(**{c: rng.permutation(x[c])})) for _ in range(20)]
            )
            - original
            for c in cols
        }
    )
