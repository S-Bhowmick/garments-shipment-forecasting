import numpy as np,pandas as pd

def snapshot(f,date):
    start=date.replace(day=1)
    end=start+pd.offsets.MonthBegin()
    x=f[(f.pieces>0)&(f.approved<date)]
    actual=x.loc[(x.sent>=start)&(x.sent<date),"usd"].sum()
    planned=x.loc[(x.due>=start)&(x.due<end),"usd"].sum()
    opened=x[x.sent.isna()|(x.sent>=date)].drop(columns=["status","sent","duration"]).copy()
    return opened,actual,planned,end

def simulate(x,pred,residual,date,end,shift=0):
    rng=np.random.default_rng(42)
    shocks={k:rng.random(5000) for k in sorted(x.seller.unique())}
    rows=[]
    for (_,r),mu in zip(x.iterrows(),pred):
        age=(date-r.approved).total_seconds()/86400
        possible=mu+residual
        possible=possible[possible>=age]
        if not len(possible):
            raise ValueError("Open age outside calibration support")
        days=np.maximum(age,np.quantile(possible,shocks[r.seller])+shift)
        rows.append(days)
    days=np.array(rows)
    horizon=((end-x.approved).dt.total_seconds()/86400).to_numpy()[:,None]
    return days<horizon,days>x.budget.to_numpy()[:,None]

def expected_partial(qty,unit_price,fraction,prob):
    if min(qty,unit_price)<0 or not 0<=prob<=1 or not 0<=fraction<=1:
        raise ValueError("Check shipment assumptions")
    return qty*unit_price*fraction*prob

def achievement(total,target):
    return total/target if target>0 else None
