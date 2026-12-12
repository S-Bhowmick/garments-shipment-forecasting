# Garment shipment forecasting

If you had time to chase a handful of orders before the end of the month, which ones would you pick? And how much of the month's shipment target would still be within reach?

Those are the two questions behind this project. I drew on my experience in garment sourcing to frame the problem and chose public data so anyone could follow the analysis. Codex wrote and ran the Python and PostgreSQL pipeline, tests and reports from that brief.

[Read the one-page report](reports/dispatch.pdf) · [Try the Excel workbook](reports/dispatch.xlsx) · [Explore the notebooks](notebooks/)

## A look at May 2018

Imagine it's May 14. Sellers have already handed **$52.21** worth of clothing to carriers. Three recent orders worth another **$65.65** are still open. Nine older orders have no recorded handoff. Before counting those nine towards the target, someone needs to find out what happened to them.

The simulation puts the month-end total at **$117.56** for the orders we can account for. That leaves a **$282.44 gap** against an illustrative $400 target. Even if all three recent orders ship this month, they can only bring the total to $117.87. Chasing them alone won't close the gap.

The estimate excludes new orders placed after May 14. The target and exchange rate of 3.5 Brazilian reais per US dollar are assumptions. To try another target, change cell **B12** on the **Dispatch** sheet in the workbook.

## How well did the forecasts hold up?

The biggest surprise was how much the average hid. The model missed the handoff date by **2.66 days** on average. For orders that ran late, the error rose to **7.36 days**, compared with **1.16 days** for orders that shipped on time. That's a good reason to check with the seller before promising a date.

| Question | What happened in testing |
| --- | --- |
| How much will ship next month? | Using last month's total beat the other methods over seven months. The average absolute error was $69.72 for value and 4 items for quantity. |
| When will an order ship? | Gradient boosting improved on the 3.07-day error of a simple median estimate. Only 54 of 66 handoffs fell inside the model's 90% prediction interval. |
| Which orders are likely to be late? | At a 15% risk threshold, logistic regression flagged 35 orders. It caught 11 of the 16 delays, but 24 flagged orders shipped on time. |

A second model caught the same number of delays and gave slightly less accurate probabilities. The [model comparison](reports/validation.md) shows how many orders a team would need to review at different thresholds.

![Monthly apparel value and item counts, with the three-month average and its forecast errors](reports/history.png)

The chart shows why the three-month average struggled. It was still catching up with the August and September 2017 peak when shipments started to fall. The [planning notebook](notebooks/planning.ipynb) compares forecasts one, three and six months ahead.

## What counts as a shipment?

The [Olist dataset](docs/source.md) records Brazilian retail orders. Here, shipment means the seller handed the parcel to a carrier. A delay means that handoff happened after the recorded shipping deadline. The customer's delivery date doesn't enter the calculation.

Only 279 apparel orders met the selection rules. To give the models more examples, training used orders across retail categories. The final test covered 66 apparel orders approved from January through July 2018 with a recorded handoff. Orders with missing handoffs may have taken longer, so the results could be optimistic.

PostgreSQL looks up each seller's track record using only handoffs recorded before the new order was approved. The [architecture notes](docs/architecture.md) explain the SQL. The [error analysis](notebooks/accuracy.ipynb) breaks down where the predictions went wrong.

For a sourcing team, the biggest gaps are factory records, schedule revisions, cancellations and partial shipments. The [data checklist](docs/readiness.md) covers what you'd need to repeat the study with purchase orders.

## Run it locally

You'll need Python 3.12, Bash, curl, Make, OpenSSL and PostgreSQL. **Use a dedicated database.** Each run replaces the contents of `apparel.orders`. Set `DATABASE_URL` to a connection string for an account that can create schemas.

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

The integration test runs the full analysis. Use `make demo` to run it again after changing [the planning assumptions](configs/plan.json). Keep the same secret `MASK_KEY` if you want identifiers to match across runs.

For Docker, fetch the data first, set `DB_PASSWORD` and `MASK_KEY`, then run `docker compose run --build --rm analysis`. The [test notes](docs/run.md) describe the storage workaround used for the Compose run and how to regenerate the PDF and workbook.

## Where to look next

- Start with [the May report](reports/management.md). After a local run, compare `private/exceptions.csv` with `private/unresolved.csv` to see which orders need follow-up.
- Check the [forecast scores](reports/evaluation.md), [delay charts](reports/risk.png) and [model assumptions](docs/models.md) before choosing a review threshold.
- See [how the data was checked](reports/profile.txt), [how sellers were compared](reports/partners.md) and [which files to keep private](docs/governance.md).

Olist's public dataset and the derived reports are covered by [CC BY-NC-SA 4.0](docs/source.md). The repository excludes raw data and order-level exports.
