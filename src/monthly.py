import numpy as np,pandas as pd

def forecast(series):
    rows=[]
    for i in range(3,len(series)+1):
        past=series.iloc[:i]
        for method,pred in {"last":past.iloc[-1],"mean3":past.tail(3).mean(),"smooth":past.ewm(alpha=.4,adjust=False).mean().iloc[-1]}.items():
            errors=[abs(r["error"]) for r in rows if r["method"]==method]
            width=np.quantile(errors,.9,method="higher") if errors else np.nan
            actual=series.iloc[i] if i<len(series) else np.nan
            rows.append(dict(month=past.index[-1]+pd.offsets.MonthBegin(),method=method,pred=pred,actual=actual,error=actual-pred,low=np.maximum(0,pred-width),high=pred+width))
    return pd.DataFrame(rows)
