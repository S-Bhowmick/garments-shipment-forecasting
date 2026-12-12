import numpy as np, pandas as pd
from src.orders import classifier, cols
from src.explain import explain
from scipy.special import expit


def test_sum():
    x = pd.DataFrame({c: range(20) for c in cols}).assign(late=[0, 1] * 10)
    m, s, p = classifier(x, x)
    impacts, base = explain(m, s, x)
    np.testing.assert_allclose(expit(impacts.sum(axis=1) + base), p(x))
