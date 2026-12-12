CREATE OR REPLACE VIEW monthly AS
WITH calendar AS (SELECT generate_series('2017-01-01'::timestamp,'2018-07-01','1 month') AS month),
plan AS (SELECT date_trunc('month',due) AS month,sum(usd) planned FROM orders GROUP BY 1),
actual AS (SELECT date_trunc('month',sent) AS month,sum(usd) usd,sum(pieces) pieces FROM orders GROUP BY 1)
SELECT month,coalesce(planned,0) planned,coalesce(usd,0) usd,coalesce(pieces,0) pieces
FROM calendar LEFT JOIN plan USING(month) LEFT JOIN actual USING(month);
