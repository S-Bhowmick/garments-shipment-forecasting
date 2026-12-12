import json
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

d=json.loads(Path("private/brief.json").read_text())
c=Canvas("private/dispatch.pdf",pagesize=(600,780))
c.setTitle("Apparel dispatch review")
navy="#132F45"
teal="#006B60"
def label(x,y,s,size=11,color=navy,bold=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    c.setFillColor(HexColor(color))
    c.drawString(x,y,str(s))
def box(x,y,w,h,color):
    c.setFillColor(HexColor(color))
    c.rect(x,y,w,h,fill=1,stroke=0)

b=d["scenarios"][0]
box(0,626,600,154,navy)
label(36,739,"OPERATIONS    /    OLIST APPAREL                                         "+d["snapshot"],11,"#92E3CC",True)
label(36,686,"Dispatch review",32,"#FFFFFF",True)
label(36,652,"Historical replay   /   Approved orders only   /   Values in USD",12,"#FFFFFF")
for i,(title,value) in enumerate([("Observed dispatch",d["actual"]),("Projected close",b["expected"]),("Target gap",b["shortfall"])]):
    x=36+i*179
    box(x,524,167,80,"#E9F5F3")
    label(x+12,579,title,11,teal,True)
    label(x+12,541,f"${value:,.2f}",22,navy,True)
label(36,486,"What needs attention",17,teal,True)
label(36,458,f"Reconcile {d['stale']} orders older than 30 days before counting them as open commitments.")
label(36,437,f"Confirm carrier scans for {d['active']} recent open orders worth ${d['open']:.2f}. Estimated delay exposure")
label(36,418,f"is ${d['exposure']:.2f}. A missed deadline can still lead to dispatch within the same month.")
label(36,376,"Timing scenarios",17,teal,True)
box(36,333,528,27,navy)
for j,h in enumerate(["Scenario","Shift (days)","Close ($)","Deferred ($)","Gap ($)"]):
    label(45+105*j,342,h,10,"#FFFFFF",True)
for i,s in enumerate(d["scenarios"]):
    y=307-i*28
    if i%2==0: box(36,y-8,528,27,"#EDF4F6")
    for j,v in enumerate([s["case"].title(),s["days"],*[f"{s[k]:.2f}" for k in ["expected","shifted","shortfall"]]]):
        label(45+j*105,y,v,11,navy,i==0)
label(36,183,"How to read the estimate",15,teal,True)
label(36,158,f"The assumed target is ${d['target']:,.2f}. Orders scheduled for the month total ${d['planned']:,.2f}.")
label(36,138,"The forecast excludes future bookings and stale records. It assumes eventual full dispatch.")
label(36,118,f"Both simulated percentiles (5th and 95th) round to ${b['low']:.2f}." if round(b['low'],2)==round(b['high'],2) else f"Simulated 90% range is ${b['low']:.2f} to ${b['high']:.2f}.")
label(36,98,"Rare deferrals affect the mean. Timing shifts are assumptions and do not establish causality.")
box(36,74,528,1,teal)
label(36,54,f"Olist Brazilian E-Commerce Public Dataset   /   CC BY-NC-SA 4.0   /   {d['fx']} BRL per USD",9)
label(36,37,"kaggle.com/datasets/olistbr/brazilian-ecommerce   /   Aggregated and simulated for educational use",9)
c.save()
