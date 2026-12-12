from src.inputs import tables

t = tables()
for k, f in t.items():
    print(
        k,
        f.shape,
        "duplicate keys",
        f.duplicated(["id", "line"] if k == "order_items" else [f.columns[0]]).sum(),
    )
    print(f.dtypes.to_string(), f.isna().sum().to_string(), sep="\n")
a = t["order_items"].merge(t["products"]).merge(t["orders"]).merge(t["customers"])
a = a[a.category.str.match("fashion_roupa|fashion_underwear", na=False)]
print(a.category.value_counts(), a.status.value_counts())
print(
    a[["approved", "sent", "due"]].agg(["min", "max"])
    if not a.sent.isna().any()
    else a[["approved", "sent", "due"]].dropna().agg(["min", "max"])
)
print(
    a[["id", "buyer", "seller"]].nunique(),
    "preapproval",
    (a.sent < a.approved).sum(),
    "missing dispatch",
    a.sent.isna().sum(),
)
print(a.groupby("seller").size().describe(), a.groupby("buyer").size().describe())
