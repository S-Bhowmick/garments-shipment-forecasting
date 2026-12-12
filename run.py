from src import brief
from src import checks, validation
from src import (
    inputs,
    prepare,
    warehouse,
    orders,
    monthly,
    charts,
    report,
    risk,
    monitor,
    explain,
)
import pandas as pd, json, os, hashlib
from pathlib import Path


def run():
    cfg = json.load(open("configs/plan.json"))
    checks.settings(cfg)
    f, m, p = warehouse.build(prepare.prepare(inputs.tables(), cfg["brl_per_usd"]))
    private = Path("private")
    private.mkdir(exist_ok=True, mode=0o700)
    out = private / "summary"
    out.mkdir(exist_ok=True)
    train, cal, t = orders.split(f)
    t = t.copy()
    model, scale, predict = orders.classifier(train, cal)
    t["risk"] = predict(t)
    reg, res = orders.dates(train, cal, t)
    (out / "validation.md").write_text(validation.evaluate(train, cal, t))
    scores = orders.metrics(train, cal, t, model, cfg["threshold"])
    impact, base = explain.explain(model, scale, t)
    fc, ms = monthly.evaluate(m)
    long, multi = monthly.horizons(m)
    long.to_csv(private / "horizons.csv", index=False)
    date = pd.Timestamp(cfg["snapshot"])
    opened, actual, planned, end = risk.snapshot(f, date)
    active, stale = risk.reconcile(opened, date)
    s, detail = risk.scenarios(active, actual, reg, res, date, end, cfg)
    q = risk.prioritize(detail, date, cfg)
    brief.export(private / "brief.json", cfg, actual, planned, q, stale, s, m, t)
    for name, table in dict(
        exceptions=q,
        unresolved=stale,
        simulations=detail,
        partners=report.partners(p, cfg["minimum"]),
        predictions=t.join(impact.add_prefix("impact_")),
        forecasts=fc,
        calendar=m,
    ).items():
        table.to_csv(private / (name + ".csv"), index=False)
    for key in ["seller", "buyer"]:
        q.groupby(key)[["usd", "exposure"]].sum().to_csv(private / (key + ".csv"))
    (out / "management.md").write_text(
        report.management(cfg, actual, planned, q, stale, s)
    )
    charts.trends(m, fc, out / "history.png")
    charts.diagnostics(t, impact, cfg, out / "risk.png")
    charts.planning(p, s, q, ms, out / "planning.png")
    sensitivity = monitor.drift(train, t).join(
        explain.importance(t, predict).rename("permutation_brier")
    )
    text = f"""# Historical evaluation

Eligible orders {len(f)} • Fit {len(train)} • Calibration {len(cal)} • Apparel test {len(t)} • Late {t.late.sum()}

{scores.fillna('').to_markdown(index=False,floatfmt=".4f")}

Date interval coverage {t.duration.between(t.lower,t.upper).mean():.2%}. Explanation base {base:.3f} log odds.

## Monthly backtest | January to July 2018

{ms.to_markdown(index=False,floatfmt=".3f")}

## August 2018 forecast from July close

{fc[fc.actual.isna()].drop(columns=["actual","error"]).to_markdown(index=False,floatfmt=".2f")}

## Horizon comparison • months ahead

{multi.to_markdown(floatfmt=".3f")}

{long[long.actual.isna()][["target","h","month","method","pred"]].to_markdown(index=False,floatfmt=".2f")}

## Distribution shift and importance

{sensitivity.to_markdown(floatfmt=".4f")}
"""
    (out / "evaluation.md").write_text(text)
    monitor.record(private / "runs.jsonl", cfg, scores, f)
    print(text)


if __name__ == "__main__":
    run()
