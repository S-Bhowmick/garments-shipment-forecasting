CREATE OR REPLACE VIEW history AS
WITH events AS (
 SELECT seller,sent,count(*) n,count(*) FILTER(WHERE sent>due) late
 FROM orders WHERE sent IS NOT NULL GROUP BY seller,sent
)
SELECT seller,sent,sum(n) OVER w total,sum(late) OVER w delays
FROM events WINDOW w AS (PARTITION BY seller ORDER BY sent ROWS UNBOUNDED PRECEDING);
