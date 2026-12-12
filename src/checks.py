def remaining(ordered, shipped, canceled=0):
    if min(ordered, shipped, canceled) < 0 or shipped + canceled > ordered:
        raise ValueError("Invalid allocation")
    return ordered - shipped - canceled


def progress(value):
    if value is not None and not 0 <= value <= 1:
        raise ValueError("Invalid progress")
    return value


def validate(t):
    import pandas as pd

    for name, f in t.items():
        key = ["id", "line"] if name == "order_items" else [f.columns[0]]
        if f[key].isna().any().any() or f.duplicated(key).any():
            raise ValueError(name)
        for col in {"approved", "sent", "due"}.intersection(f):
            f[col] = pd.to_datetime(f[col], errors="raise")
    if not t["order_items"].brl.ge(0).all():
        raise ValueError("Invalid price")
    items = t["order_items"]
    for key, ref, parent in [
        (items, "id", "orders"),
        (items, "product", "products"),
        (t["orders"], "customer", "customers"),
    ]:
        if not key[ref].isin(t[parent][ref]).all():
            raise ValueError(f"Orphan {ref}")
    if items[["seller", "due"]].isna().any().any() or t["customers"].buyer.isna().any():
        raise ValueError("Missing seller, buyer or deadline")


def settings(c):
    import math
    import datetime

    if not all(
        math.isfinite(c[k])
        for k in (
            "target",
            "threshold",
            "minimum",
            "urgency",
            "stress_days",
            "brl_per_usd",
        )
    ):
        raise ValueError("Nonfinite setting")
    if (
        c["brl_per_usd"] <= 0
        or c["minimum"] < 1
        or min(c["target"], c["urgency"]) < 0
        or not 0 <= c["threshold"] <= 1
    ):
        raise ValueError("Invalid planning assumptions")
    if (
        not "2018-01-01"
        <= datetime.date.fromisoformat(c["snapshot"]).isoformat()
        < "2018-08-01"
    ):
        raise ValueError(
            "Snapshot must follow calibration within the evaluation period"
        )
