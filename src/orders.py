import numpy as np,pandas as pd

cols=["units","price","budget","weekday","experience","prior","pieces"]

def split(f):
    f=f.copy().sort_values("id")
    f["late"]=(f.sent>f.due).astype(int)
    return (f[f.sent<"2017-10-01"],f[(f.approved>="2017-10-01")&(f.sent<"2018-01-01")],
        f[(f.pieces>0)&(f.approved>="2018-01-01")&(f.approved<"2018-08-01")&f.sent.notna()])

def classifier(train,cal):
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=500)).fit(train[cols],train.late)
    def raw(x):
        return model.decision_function(x[cols]).reshape(-1,1)
    scale=LogisticRegression().fit(raw(cal),cal.late)
    def probability(x):
        return scale.predict_proba(raw(x))[:,1]
    return model,scale,probability

def dates(train,cal,test):
    from sklearn.ensemble import HistGradientBoostingRegressor
    model=HistGradientBoostingRegressor(loss="absolute_error",max_leaf_nodes=12,max_iter=60,early_stopping=False,random_state=42).fit(train[cols],train.duration)
    pred=model.predict(test[cols]).clip(0)
    residual=cal.duration.to_numpy()-model.predict(cal[cols])
    width=np.quantile(abs(residual),.9,method="higher")
    test["days"]=pred
    test["predicted"]=test.approved+pd.to_timedelta(pred,unit="D")
    test["lower"]=(pred-width).clip(0)
    test["upper"]=pred+width
    return model,residual
