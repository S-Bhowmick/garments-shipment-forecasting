import numpy as np,pandas as pd

cols=["units","price","budget","weekday","experience","prior","pieces"]

def split(f):
    f=f.copy().sort_values("id")
    f["late"]=(f.sent>f.due).astype(int)
    return (f[f.sent<"2017-10-01"],f[(f.approved>="2017-10-01")&(f.sent<"2018-01-01")],
        f[(f.pieces>0)&(f.approved>="2018-01-01")&(f.approved<"2018-08-01")&f.sent.notna()])
