import pandas as pd, json, os
from pathlib import Path


def read(path, mapping, connection=None, sheet=0):
    if connection is not None:
        frame = pd.read_sql_query(path, connection)
    elif str(path).endswith(".xlsx"):
        frame = pd.read_excel(path, sheet_name=sheet)
    else:
        frame = pd.read_csv(path)
    return frame[list(mapping)].rename(columns=mapping)


def tables():
    root = Path(os.getenv("DATA", "data"))
    return {
        k: read(root / f"olist_{k}_dataset.csv", m)
        for k, m in json.load(open(os.getenv("MAP", "configs/map.json"))).items()
    }
