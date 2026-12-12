import hashlib, zipfile, pathlib, subprocess

root = pathlib.Path("data")
root.mkdir(exist_ok=True)
archive = root / "olist.zip"
subprocess.run(
    [
        "curl",
        "-fsSL",
        "https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce",
        "-o",
        str(archive),
    ],
    check=True,
)
if (
    hashlib.sha256(archive.read_bytes()).hexdigest()
    != "967e41e04fc306fe604e2a693f488995a8b41e5047418f8a5c8e4abd6deca784"
):
    raise ValueError("Review changed archive before use")
with zipfile.ZipFile(archive) as z:
    for table in ["orders", "order_items", "products", "customers"]:
        z.extract(f"olist_{table}_dataset.csv", root)
