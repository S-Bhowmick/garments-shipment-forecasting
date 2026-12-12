CREATE MATERIALIZED VIEW IF NOT EXISTS seller_history_cache AS SELECT * FROM history;
REFRESH MATERIALIZED VIEW seller_history_cache;
CREATE UNIQUE INDEX IF NOT EXISTS asof_idx ON seller_history_cache(seller,sent);
CREATE OR REPLACE VIEW features AS
SELECT o.*, extract(epoch FROM due-approved)/86400 budget,
 extract(isodow FROM approved) weekday,
 coalesce(h.total,0) experience,(coalesce(h.delays,0)+1)/(coalesce(h.total,0)+10) prior,
 extract(epoch FROM o.sent-approved)/86400 duration
FROM orders o LEFT JOIN LATERAL (
 SELECT total,delays FROM seller_history_cache s
 WHERE s.seller=o.seller AND s.sent<o.approved ORDER BY s.sent DESC LIMIT 1
) h ON true;
