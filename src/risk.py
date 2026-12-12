import numpy as np, pandas as pd


def snapshot(f, date):
    start = date.replace(day=1)
    end = start + pd.offsets.MonthBegin()
    x = f[(f.pieces > 0) & (f.approved < date)]
    actual = x.loc[(x.sent >= start) & (x.sent < date), "usd"].sum()
    planned = x.loc[(x.due >= start) & (x.due < end), "usd"].sum()
    opened = (
        x[x.sent.isna() | (x.sent >= date)]
        .drop(columns=["status", "sent", "duration"])
        .copy()
    )
    return opened, actual, planned, end


def simulate(x, pred, residual, date, end, shift=0):
    rng = np.random.default_rng(42)
    shocks = {k: rng.random(5000) for k in sorted(x.seller.unique())}
    rows = []
    for (_, r), mu in zip(x.iterrows(), pred):
        age = (date - r.approved).total_seconds() / 86400
        possible = mu + residual
        possible = possible[possible >= age]
        if not len(possible):
            raise ValueError("Open age outside calibration support")
        days = np.maximum(age, np.quantile(possible, shocks[r.seller]) + shift)
        rows.append(days)
    days = np.array(rows).reshape(len(x), 5000)
    horizon = ((end - x.approved).dt.total_seconds() / 86400).to_numpy()[:, None]
    return days < horizon, days > x.budget.to_numpy()[:, None], days


def expected_partial(qty, unit_price, fraction, prob):
    if min(qty, unit_price) < 0 or not 0 <= prob <= 1 or not 0 <= fraction <= 1:
        raise ValueError("Check shipment assumptions")
    return qty * unit_price * fraction * prob


def achievement(total, target):
    return total / target if target > 0 else None


def scenarios(x, actual, model, residual, date, end, cfg):
    from src.orders import cols

    pred = model.predict(x[cols]) if len(x) else []
    rows = []
    detail = []
    for label, shift in [
        ("baseline", 0),
        ("optimistic", -2),
        ("pessimistic", 7),
        ("custom", cfg["stress_days"]),
    ]:
        inside, late, draws = simulate(x, pred, residual, date, end, shift)
        future = x.usd.to_numpy() @ inside
        total = actual + future
        low, high = np.quantile(total, [0.05, 0.95])
        rows.append(
            dict(
                case=label,
                days=shift,
                expected=total.mean(),
                future=future.mean(),
                items=(x.pieces.to_numpy() @ inside).mean(),
                shifted=x.usd.sum() - future.mean(),
                low=low,
                high=high,
                achievement=achievement(total.mean(), cfg["target"]),
                shortfall=max(0, cfg["target"] - total.mean()),
            )
        )
        detail.append(
            x[["id", "seller", "buyer", "usd", "due"]].assign(
                expected_date=x.approved + pd.to_timedelta(draws.mean(1), unit="D"),
                remaining_days=draws.mean(1)
                - (date - x.approved).dt.total_seconds() / 86400,
                deviation_days=draws.mean(1) - x.budget,
                case=label,
                delay=late.mean(1),
                within=inside.mean(1),
            )
        )
    summary = pd.DataFrame(rows)
    summary["change"] = summary.expected - summary.expected.iloc[0]
    summary["achievement_change"] = (
        summary.change / cfg["target"] if cfg["target"] else None
    )
    return summary, pd.concat(detail)


def prioritize(detail, date, cfg):
    queue = detail[detail.case == "baseline"].copy()
    queue["exposure"] = queue.usd * queue.delay
    queue["priority"] = queue.exposure * (
        1 + cfg["urgency"] / (1 + (queue.due - date).dt.days.clip(lower=0))
    )
    queue["action"] = np.where(
        queue.due < date,
        "Verify handoff immediately",
        np.where(queue.delay >= cfg["threshold"], "Review capacity", "Monitor"),
    )
    return queue.sort_values("priority", ascending=False)


def reconcile(opened, date):
    stale = opened.approved < date - pd.Timedelta(days=30)
    return opened[~stale], opened[stale]
