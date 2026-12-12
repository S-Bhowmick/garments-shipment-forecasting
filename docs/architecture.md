# Architecture and dictionary
```mermaid
erDiagram
  CUSTOMERS ||--o{ ORDERS : buyer
  ORDERS ||--|{ ITEMS : includes
  PRODUCTS ||--o{ ITEMS : classifies
  ORDERS ||--o| FACT : eligible
  FACT }o--o| HISTORY : prior
  FACT }o--o| MONTHLY : dispatch
  FACT }o--o{ PARTNERS : summarizes
```

Four mapped CSV inputs flow through validation, basket aggregation and HMAC masking into PostgreSQL via transactional COPY. SQL files 01–06 bootstrap an empty or compatible schema in order. Each run replaces the demo fact table and refreshes history. Downstream Python fits models and produces private files.

| Object | Meaning |
|---|---|
| apparel.orders | One eligible order. id, seller and buyer are masked. approved, due and nullable sent use local naive time. status is retrospective. price and units cover the basket in BRL and lines. usd and pieces cover apparel only. |
| history | Seller and handoff time. Combine simultaneous events before accumulating counts and delays. |
| seller_history_cache | Indexed materialized history for backward searches. |
| features | Lateral join retrieves latest strictly earlier history. experience counts handoffs. prior adds one delay to ten assumed events. budget and duration use days. weekday is ISO 1–7. |
| monthly | Due USD and dispatched USD and units by calendar month. Due totals include unresolved records. Missing months assumed zero. |
| partners | Buyer or seller aggregates. share is shipped value concentration. spread is SD of signed deviation in days. unresolved excludes final cancellations. |
