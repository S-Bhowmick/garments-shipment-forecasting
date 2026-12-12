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

## From event to decision
```mermaid
flowchart LR
 A[Olist export] --> B[Map and validate]
 B --> C[Mask identifiers]
 C --> D[(PostgreSQL)]
 D --> E[As-of seller features]
 E --> F[Fit through Sep 2017]
 F --> G[Calibrate Oct to Dec]
 G --> H[Evaluate Jan to Jul 2018]
 D --> I[Monthly handoff totals]
 I --> J[Rolling forecasts]
 G --> K[May open orders]
 K --> L[Seller shock simulation]
 L --> M[Restricted review queue]
 L --> N[Aggregate brief]
 N --> O[PDF and Excel]
```

The time windows exclude training labels unavailable by their cutoff. Current dispatch status is discarded before scoring open orders. The calendar model includes future business implicitly through historical totals. The May replay freezes the known book. Never add those two forecasts.
