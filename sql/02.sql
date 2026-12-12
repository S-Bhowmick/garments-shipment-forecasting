CREATE INDEX IF NOT EXISTS seller_history ON orders(seller,sent) INCLUDE(due);
CREATE INDEX IF NOT EXISTS apparel_dispatch ON orders(sent) WHERE pieces>0;
