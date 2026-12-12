import json


def export(path, cfg, actual, planned, q, stale, s, m, t):
    package = dict(
        snapshot=cfg["snapshot"],
        fx=cfg["brl_per_usd"],
        target=cfg["target"],
        actual=actual,
        planned=planned,
        exposure=q.exposure.sum(),
        active=len(q),
        stale=len(stale),
        open=q.usd.sum(),
        scenarios=s.to_dict("records"),
        monthly=m.assign(month=m.month.dt.strftime("%Y-%m")).to_dict("records"),
        test=len(t),
        late=int(t.late.sum()),
        mae=(t.days - t.duration).abs().mean(),
    )
    path.write_text(json.dumps(package, allow_nan=False, indent=2))
