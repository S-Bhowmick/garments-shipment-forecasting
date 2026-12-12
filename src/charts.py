import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update(
    {
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.titlelocation": "left",
        "axes.titleweight": "bold",
        "axes.prop_cycle": plt.cycler(color=["#086758", "#c35925", "#4469aa"]),
    }
)


def save(fig, path):
    fig.tight_layout(pad=2)
    fig.savefig(path, dpi=145)
    plt.close(fig)


def trends(m, fc, path):
    fig, axes = plt.subplots(2, 2, figsize=(13, 7))
    for col, key in enumerate(["usd", "pieces"]):
        ax = axes[0, col]
        a = fc[(fc.target == key) & (fc.method == "mean3")]
        ax.plot(m.month, m[key], label="Actual")
        if not col:
            ax.plot(m.month, m.planned, label="Due")
        ax.plot(a.month, a.pred, label="3-month mean")
        ax.fill_between(
            a.month, a.low, a.high, alpha=0.12, label="Historical error band"
        )
        ax.legend(fontsize=8)
        ax.set_title("Apparel dispatch • " + key.upper())
        axes[1, col].bar(a.month, a.error, width=20)
        axes[1, col].set_title("Actual minus forecast • " + key.upper())
        for b in axes[:, col]:
            b.tick_params(axis="x", rotation=35)
    save(fig, path)


def diagnostics(t, impact, cfg, path):
    from sklearn.metrics import ConfusionMatrixDisplay, PrecisionRecallDisplay
    from sklearn.calibration import CalibrationDisplay

    fig, ax = plt.subplots(2, 3, figsize=(14, 8))
    a, b, c, d, e, f = ax.flat
    a.hist(t.risk, bins=12)
    a.set_title("Approval risk • order count")
    ConfusionMatrixDisplay.from_predictions(
        t.late, t.risk >= cfg["threshold"], ax=b, colorbar=False, cmap="GnBu"
    )
    b.set_title("Delay flag")
    PrecisionRecallDisplay.from_predictions(t.late, t.risk, ax=c, name="Logistic")
    CalibrationDisplay.from_predictions(
        t.late, t.risk, n_bins=5, strategy="quantile", ax=d, name="Logistic"
    )
    impact.abs().mean().sort_values().plot.barh(ax=e)
    e.set_title("Mean absolute SHAP • log odds")
    impact.loc[t.risk.idxmax()].sort_values().plot.barh(ax=f)
    f.set_title("Highest risk • log odds impact")
    fig.suptitle("Apparel approvals | January – July 2018", y=1)
    save(fig, path)


def planning(p, s, q, scores, path):
    fig, axes = plt.subplots(2, 3, figsize=(14, 8))
    for kind, ax in zip(["seller", "buyer"], axes[0]):
        p[p.kind == kind].shipped.nlargest(8).reset_index(drop=True).plot.bar(
            ax=ax, rot=0
        )
        ax.set_title("Top " + kind + "s • shipped USD by index")
    q.exposure.reset_index(drop=True).plot.bar(ax=axes[0, 2], rot=0)
    axes[0, 2].set_title("May replay • exposed USD by priority")
    s.set_index("case").expected.plot.barh(ax=axes[1, 0])
    axes[1, 0].set_title("May book • projected USD")
    for key, ax in zip(["usd", "pieces"], axes[1, 1:]):
        scores[scores.target == key].set_index("method").mae.plot.barh(ax=ax)
        ax.set_title("Jan–Jul 2018 MAE • " + key)
    save(fig, path)
