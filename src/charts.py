import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"axes.titlelocation":"left","axes.titleweight":"bold","axes.prop_cycle":plt.cycler(color=["#086758","#c35925","#4469aa"])})

def save(fig,path):
    fig.tight_layout(pad=2)
    fig.savefig(path,dpi=145)
    plt.close(fig)

def trends(m,fc,path):
    fig,axes=plt.subplots(2,2,figsize=(13,7))
    for col,key in enumerate(["usd","pieces"]):
        ax=axes[0,col]
        a=fc[(fc.target==key)&(fc.method=="mean3")]
        ax.plot(m.month,m[key],label="Actual")
        if not col: ax.plot(m.month,m.planned,label="Due")
        ax.plot(a.month,a.pred,label="3-month mean")
        ax.fill_between(a.month,a.low,a.high,alpha=.12,label="Historical error band")
        ax.legend(fontsize=8)
        ax.set_title("Apparel dispatch • "+key.upper())
        axes[1,col].bar(a.month,a.error,width=20)
        axes[1,col].set_title("Actual minus forecast • "+key.upper())
        for b in axes[:,col]: b.tick_params(axis="x",rotation=35)
    save(fig,path)
