CREATE SCHEMA IF NOT EXISTS apparel;
SET search_path=apparel;
CREATE TABLE IF NOT EXISTS orders(
 id text PRIMARY KEY, seller text NOT NULL, buyer text NOT NULL,
 approved timestamp NOT NULL, due timestamp CHECK(due>=approved),
 sent timestamp CHECK(sent>=approved), status text NOT NULL,
 units int CHECK(units>0), price numeric CHECK(price>=0),
 pieces int CHECK(pieces BETWEEN 0 AND units), usd numeric CHECK(usd>=0)
);
