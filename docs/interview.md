# Interview practice

**Why pool categories?** Only 279 eligible apparel baskets exist. Pooling stabilizes estimates but introduces domain shift. Present apparel-only metrics and revalidate before procurement use.

**What does a false positive cost?** At 15% the classifier flags 35 cases, 24 of which shipped on time. Elicit review cost and avoidable delay impact and tune on an independent period.

**Can Brier improve without changing AUC?** Monotone recalibration preserves ordering while changing probability errors. The improvement here is small and calibration bins on 66 cases are noisy.

**Where can SQL leak?** Whole-history seller aggregates expose later outcomes. Window by time and look up only prior handoffs. The integration test independently counts earlier events for every order.

**Why validate pandas joins?** A many-to-many product join multiplies financial totals. Check unique keys and cardinality. Production ingestion should also quarantine unmatched keys and reconcile source totals.

**Why median duration?** It minimizes expected absolute error. Boosting estimates conditional medians. RMSE additionally exposes long misses.

**How do you explain a flag?** Add the local log odds contributions to the calibrated base and apply sigmoid. A large prior-risk contribution warrants reviewing scans but cannot identify the cause.

**How would operational data help?** Capture availability times, model competing cancellation events, treat open orders as censored and reconstruct partial balances before backtesting.

**Why simulate shared disruptions?** Independent draws can understate joint delay. Common seller percentiles impose strong co-movement that should be checked empirically.

**What should I demonstrate?** Show the baseline comparison, trace the highest priority private exception through features and discuss why nine stale records require reconciliation.

## Interview case study

**Would you deploy the challenger?** Its AUC moved from 0.6713 to 0.6744 but its average precision fell from 0.4960 to 0.4663. Both caught 11 late orders and produced 24 false alerts. Four classifications disagreed. Keep the simpler logistic model pending an untouched evaluation with operational costs.

**Why resample sellers?** Several orders can share fulfillment problems. Sample 16 seller groups with replacement and score both models on the same orders each draw. A Brier change interval from -0.0066 to 0.0246 crosses zero. This does not establish equivalence, and 16 groups give little information about rare shocks.

**What would you tell a sourcing manager about MAE?** The 2.66-day average masks 7.36 days on late shipments versus 1.16 days on on-time shipments. The outcome is unknown at approval. Do not promise a 2.66-day tolerance. Validate a late-tail model before planning escalation deadlines.

**How do you prevent invalid inputs contaminating SQL?** Reject duplicate keys, missing references and invalid rates before COPY. PostgreSQL transactions roll back failed loads. The shared schema is a single-run demo. In production, load immutable batches and switch a view only after reconciliation.

**Why can the forecast mean fall below the 5th percentile?** Most draws dispatch the entire recent book. A small number defer value. With a mass point at full dispatch, both central quantiles can coincide while rare misses lower the mean.

**What are the limits of the public data?** Price is merchandise value, the seller is a retail counterparty and each line counts as one item. A UK procurement system would require contract-level FX, schedule versions, factories and measured lead times. Review licence and privacy obligations before any transfer..
