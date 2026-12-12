import numpy as np,pandas as pd

def snapshot(f,date):
    start=date.replace(day=1)
    end=start+pd.offsets.MonthBegin()
    x=f[(f.pieces>0)&(f.approved<date)]
    actual=x.loc[(x.sent>=start)&(x.sent<date),"usd"].sum()
    planned=x.loc[(x.due>=start)&(x.due<end),"usd"].sum()
    opened=x[x.sent.isna()|(x.sent>=date)].drop(columns=["status","sent","duration"]).copy()
    return opened,actual,planned,end
