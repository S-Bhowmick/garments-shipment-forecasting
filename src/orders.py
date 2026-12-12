import numpy as np, pandas as pd

cols = ["units", "price", "budget", "weekday", "experience", "prior", "pieces"]


def split(f):
    f = f.copy().sort_values("id")
    f["late"] = (f.sent > f.due).astype(int)
    return (
        f[f.sent < "2017-10-01"],
        f[(f.approved >= "2017-10-01") & (f.sent < "2018-01-01")],
        f[
            (f.pieces > 0)
            & (f.approved >= "2018-01-01")
            & (f.approved < "2018-08-01")
            & f.sent.notna()
        ],
    )


def classifier(train, cal):
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=500)).fit(
        train[cols], train.late
    )

    def raw(x):
        return model.decision_function(x[cols]).reshape(-1, 1)

    scale = LogisticRegression().fit(raw(cal), cal.late)

    def probability(x):
        return scale.predict_proba(raw(x))[:, 1]

    return model, scale, probability


def dates(train, cal, test):
    from sklearn.ensemble import HistGradientBoostingRegressor

    model = HistGradientBoostingRegressor(
        loss="absolute_error",
        max_leaf_nodes=12,
        max_iter=60,
        early_stopping=False,
        random_state=42,
    ).fit(train[cols], train.duration)
    pred = model.predict(test[cols]).clip(0)
    residual = cal.duration.to_numpy() - model.predict(cal[cols])
    width = np.quantile(abs(residual), 0.9, method="higher")
    test["days"] = pred
    test["predicted"] = test.approved + pd.to_timedelta(pred, unit="D")
    test["lower"] = (pred - width).clip(0)
    test["upper"] = pred + width
    return model, residual


def metrics(train, cal, test, model, threshold):
    from sklearn.metrics import (
        brier_score_loss,
        average_precision_score,
        roc_auc_score,
        precision_recall_fscore_support,
    )

    scores = []
    y = test.late
    for name, p in [
        ("constant", np.full(len(test), cal.late.mean())),
        ("raw", model.predict_proba(test[cols])[:, 1]),
        ("calibrated", test.risk),
    ]:
        precision, recall, f1, _ = precision_recall_fscore_support(
            y, p >= threshold, average="binary", zero_division=0
        )
        scores.append(
            dict(
                model=name,
                brier=brier_score_loss(y, p),
                ap=average_precision_score(y, p),
                auc=roc_auc_score(y, p),
                precision=precision,
                recall=recall,
                f1=f1,
            )
        )
    for name, p in [("median", train.duration.median()), ("boosted", test.days)]:
        e = test.duration - p
        scores.append(
            dict(
                model=name,
                mae_days=e.abs().mean(),
                rmse_days=np.sqrt((e**2).mean()),
                within3=(e.abs() <= 3).mean(),
            )
        )
    return pd.DataFrame(scores)
