import {Workbook,SpreadsheetFile} from "@oai/artifact-tool";
import fs from "node:fs";
const d=JSON.parse(fs.readFileSync("private/brief.json"));
const w=Workbook.create(), a=w.worksheets.add("Dispatch"), b=w.worksheets.add("History");
function setup(s,title,sub,cols,n){
s.showGridLines=false;
const end=String.fromCharCode(64+cols.length);
s.getRange("A1:"+end+n).format.columnWidth=17;
s.getRange("A1:A"+n).format.columnWidth=24;
s.getRange("A1:"+end+n).format.rowHeight=22;
for (const [i,text] of [[1,title],[2,sub]]){
const r=s.getRange("A"+i+":"+end+i);r.merge();s.getRange("A"+i).values=[[text]];
r.format.fill=i===1?"#132F45":"#E2F3EF";r.format.font={bold:true,size:i===1?15:10,color:i===1?"#FFFFFF":"#006B60"}}
const head=s.getRange("A4:"+end+"4");head.values=[cols];head.format.fill="#006B60";head.format.font={bold:true,color:"#FFFFFF"};
for(let i=5;i<=n;i+=2)s.getRange("A"+i+":"+end+i).format.fill="#EEF5F7";
s.freezePanes.freezeRows(4)
}
setup(a,"Dispatch review   /   "+d.snapshot,"USD   •   Change the blue target in B12 to compare shortfalls. Future bookings excluded.",["Scenario","Shift (days)","Expected new","Close","Deferred","Target gap","Achievement"],8)
a.getRange("A5:C8").values=d.scenarios.map(s=>[s.case,s.days,s.future]);
for(let i=5;i<=8;i++)a.getRange("D"+i+":G"+i).formulas=[["=$B$10+C"+i,"=$B$11-C"+i,"=MAX(0,$B$12-D"+i+")",'=IF($B$12>0,D'+i+'/$B$12,"N/A")']];
a.getRange("A10:B15").values=[["Dispatched",d.actual],["Recent open",d.open],["Assumed target",d.target],["Scheduled",d.planned],["Delay exposure",d.exposure],["Stale orders",d.stale]];
a.getRange("B12").format.font={bold:true,color:"#175FC0"};a.getRange("B12").format.fill="#DDEEFF";
for(const r of ["C5:F8","B10:B14"])a.getRange(r).setNumberFormat('"$"#,##0.00');
a.getRange("G5:G8").setNumberFormat("0.0%");
const notes=["Review stale orders separately. Exposure measures timing risk.","Expected new is simulated dispatch from recent open orders.","Source • Olist Brazilian E-Commerce Public Dataset, CC BY-NC-SA 4.0","https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce","Simulation • 5,000 draws, shared seller shocks. BRL per USD = "+d.fx];
notes.forEach((v,i)=>{let r=a.getRange("A"+(18+i)+":G"+(18+i));r.merge();r.values=[[v]];r.format.font={color:"#34536B",size:10}});
setup(b,"Monthly dispatch history","Olist apparel   /   USD and item counts   /   Actual less due",["Month","Due USD","Actual USD","Items","Variance USD"],23);
b.getRange("A5:D23").values=d.monthly.map(m=>[m.month,m.planned,m.usd,m.pieces]);
for(let i=5;i<=23;i++)b.getRange("E"+i).formulas=[["=C"+i+"-B"+i]];
for(const r of ["B5:C23","E5:E23"])b.getRange(r).setNumberFormat('#,##0.00;[Red](#,##0.00);"-"');
await (await SpreadsheetFile.exportXlsx(w)).save("private/dispatch.xlsx");
console.log(a.getRange("D5:G5").values);
fs.writeFileSync("private/check.png",new Uint8Array(await (await w.render({sheetName:"Dispatch",range:"A1:G22",scale:0.75,format:"png"})).arrayBuffer()));
