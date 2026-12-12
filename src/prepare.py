from src.checks import validate
from src.privacy import mask


def prepare(t, fx):
    validate(t)
    x = t["order_items"].merge(t["products"], how="left", validate="m:1")
    clothing = x.category.str.match("fashion_roupa|fashion_underwear", na=False)
    x["pieces"] = clothing.astype(int)
    x["value"] = x.brl.where(clothing, 0) / fx
    g = x.groupby("id")
    a = g.agg(
        seller=("seller", "first"),
        due=("due", "first"),
        units=("line", "size"),
        price=("brl", "sum"),
        pieces=("pieces", "sum"),
        usd=("value", "sum"),
    )
    a = a[(g.seller.nunique() == 1) & (g.due.nunique() == 1)].reset_index()
    a = a.merge(t["orders"], validate="1:1").merge(t["customers"], validate="m:1")
    a = a[
        a.approved.notna()
        & (a.due >= a.approved)
        & (a.sent.isna() | (a.sent >= a.approved))
    ].copy()
    for c in ["id", "seller", "buyer"]:
        a[c] = a[c].map(mask)
    return a["id seller buyer approved due sent status units price pieces usd".split()]
