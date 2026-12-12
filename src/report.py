import pandas as pd

def partners(p,minimum):
    p=p.copy()
    p["score"]=(100*(p.reliability*p.resolved+9)/(p.resolved+10)).where(p.resolved>=minimum)
    return p.sort_values("score",ascending=False)
