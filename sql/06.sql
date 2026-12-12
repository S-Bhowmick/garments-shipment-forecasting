CREATE OR REPLACE VIEW partners AS
WITH groups AS (
SELECT CASE WHEN grouping(seller)=0 THEN 'seller' ELSE 'buyer' END kind,
coalesce(seller,buyer) entity,count(*) orders,count(sent) resolved,
sum(usd) FILTER(WHERE sent IS NOT NULL) shipped,sum(pieces) FILTER(WHERE sent IS NOT NULL) items,
avg((sent<=due)::int) reliability,avg((status='canceled')::int) cancellations,
avg(extract(epoch FROM sent-due)/86400) FILTER(WHERE sent>due) late_days,
stddev_samp(extract(epoch FROM sent-due)/86400) spread,
sum(usd) FILTER(WHERE sent IS NULL AND status<>'canceled') unresolved
FROM orders WHERE pieces>0 GROUP BY GROUPING SETS ((seller),(buyer)))
SELECT *, shipped/sum(shipped) OVER(PARTITION BY kind) AS share FROM groups;
