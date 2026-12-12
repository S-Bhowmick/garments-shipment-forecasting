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
