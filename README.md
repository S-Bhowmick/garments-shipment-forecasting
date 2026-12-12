# Garments Shipment Forecasting & Predictive Intelligence

A Python and PostgreSQL study of apparel dispatch planning using the [Olist public dataset](docs/source.md). The sourcing brief and public-data direction came from the requester. Codex implemented, executed and documented this private prototype. No company records or remote repository.

## Management review

Start with the [one-page brief](reports/dispatch.pdf) or [Excel scenario workbook](reports/dispatch.xlsx). Change Dispatch B12 to explore a different target. The starting target is an assumption. These are historical simulations using Olist data under [CC BY-NC-SA](docs/source.md).

The [second classifier](reports/validation.md) matched the original alert counts but scored worse on probability error. Keep the logistic model for review. The [error notebook](notebooks/accuracy.ipynb) shows a 7.36-day average error for late orders versus 1.16 days for on-time orders. The [planning notebook](notebooks/planning.ipynb) examines concentration and longer horizons.

## Findings
- The previous month's total had the lowest one-step MAE among the evaluated methods over January–July 2018, USD 69.72 and 4 items. The implied August estimate was USD 91 and 7 items. These historical estimates use a planning assumption of 3.5 BRL per USD.
- On 66 resolved apparel test orders the boosted date model reduced MAE from 3.07 to 2.66 days. Its nominal 90% interval covered only 81.82%. Calibrated logistic risk identified 11 of 16 late orders with 24 false alerts. Use human review.
- A seller is a retail counterparty. Factory capacity, sourcing PO revisions and partial shipments cannot be inferred. Collect the [missing events](docs/readiness.md) before operational use.

![Calendar analysis](reports/history.png)

## Reproduce locally
Use Python 3.12, curl, make and a **dedicated** PostgreSQL database. The loader replaces apparel.orders in that database. Use a fresh database and an account allowed to create schemas. From the repository root run the following in Bash with DATABASE_URL set to your connection string.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export MASK_KEY=$(openssl rand -hex 32)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
make fetch
python profile_data.py
make test
make integration
```

Keep MASK_KEY stable across runs for consistent identifiers. The archive hash is pinned. The integration test executes the analysis. Use make demo for subsequent runs. For Docker after fetching data, export DB_PASSWORD and MASK_KEY and run `docker compose run --build --rm analysis`. Native and Compose integration tests passed. The tested Compose run used a flattened PostgreSQL 16 Alpine image to fit disk limits. See [verification notes](docs/run.md).

## Walkthrough
1. Follow [source assessment](reports/profile.txt) into [architecture](docs/architecture.md). configs/map.json controls column names. The demo reads CSV. src.inputs.read also accepts Excel sheets and trusted database queries through Python.
2. Compare [backtests](reports/evaluation.md), [risk diagnostics](reports/risk.png) and [model cards](docs/models.md). Reopen notebooks/apparel.ipynb after running the pipeline.
3. Read [partner analysis](reports/partners.md), [management replay](reports/management.md) and [planning charts](reports/planning.png). In private/exceptions.csv, inspect priority, conditional delay and the proposed action. Check unresolved.csv before acting. Shift assumptions in configs/plan.json and rerun. The evaluation calendar is fixed to Olist.
4. Inspect private/runs.jsonl for provenance. Keep private outputs local. See [governance](docs/governance.md), [execution record](docs/run.md) and [interview guide](docs/interview.md).

Next validation requires more seasons, original and revised schedules, a timestamped cancellation ledger and factory-linked production history. No commercial savings or production readiness claimed.
