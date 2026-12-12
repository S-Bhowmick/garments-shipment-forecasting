import pandas as pd
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
from src.orders import cols


def challenger(train, cal, test):
    model = HistGradientBoostingClassifier(
        max_leaf_nodes=8, max_iter=60, early_stopping=False, random_state=42
    ).fit(train[cols], train.late)

    def logits(frame):
        return model.decision_function(frame[cols]).reshape(-1, 1)

    scale = LogisticRegression().fit(logits(cal), cal.late)
    return scale.predict_proba(logits(test))[:, 1]


def paired(test, n=2000):
    groups = test.groupby("seller").indices
    blocks = list(groups.values())
    rng = np.random.default_rng(42)
    diff = (test.late - test.challenger) ** 2 - (test.late - test.risk) ** 2
    means = [
        diff.iloc[
            np.concatenate(
                [blocks[i] for i in rng.integers(len(blocks), size=len(blocks))]
            )
        ].mean()
        for _ in range(n)
    ]
    return np.quantile(means, [0.025, 0.975])


def alerts(t):
    rows = []
    for key in ["risk", "challenger"]:
        p = t[key]
        for threshold in [0.1, 0.15, 0.25, 0.4]:
            flagged = p >= threshold
            hits = t.late[flagged].sum()
            rows.append(
                dict(
                    model=key,
                    cutoff=threshold,
                    alerts=flagged.sum(),
                    hits=hits,
                    missed=t.late.sum() - hits,
                    auc=roc_auc_score(t.late, p),
                    ap=average_precision_score(t.late, p),
                    brier=brier_score_loss(t.late, p),
                )
            )
    return pd.DataFrame(rows)


def by_month(t):
    return (
        t.assign(
            month=t.approved.dt.strftime("%Y-%m"),
            error=(t.days - t.duration).abs(),
            covered=t.duration.between(t.lower, t.upper),
            loss=(t.late - t.risk) ** 2,
        )
        .groupby("month")
        .agg(
            orders=("late", "size"),
            late=("late", "sum"),
            mae=("error", "mean"),
            coverage=("covered", "mean"),
            brier=("loss", "mean"),
        )
    )


def evaluate(train, cal, t):
    t["challenger"] = challenger(train, cal, t)
    lo, hi = paired(t)
    return f"""# Delay model sensitivity

Risk denotes calibrated logistic regression. Challenger denotes calibrated boosted trees. Both use the original split. These comparisons revisit a known test set. Keep thresholds fixed for any future blind evaluation.

{alerts(t).to_markdown(index=False,floatfmt=".4f")}

The 95% seller bootstrap interval for Brier change (challenger minus logistic) is [{lo:.4f}, {hi:.4f}]. Negative favors the challenger. Resampling {t.seller.nunique()} sellers preserves within-seller dependence but ignores common calendar shocks and model fitting uncertainty.

## Logistic and date results by approval month

{by_month(t).to_markdown(floatfmt=".3f")}
"""
