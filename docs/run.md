# Review record
- python fetch.py and python profile_data.py verified Olist inputs. reports/profile.txt covers mapped columns. 99,441 source orders yielded 96,037 eligible retail records.
- python run.py applied sql/01–06, fitted models and generated private outputs. reports holds selected Olist summaries. See docs/models.md for assumptions and limitations.
- INTEGRATION=1 python -m pytest -q passed 12 tests in 20.34 seconds with one environment plugin deprecation warning. This included the PostgreSQL history comparison and full reporting path.
- docker compose config validated. docker build with a BuildKit certs secret pointing at the host CA bundle succeeded. docker run --rm apparel-demo python -m pytest -q passed 11 tests with database integration skipped. Compose startup exhausted local disk during analysis container creation. Full Compose execution remains unverified.
- Git history records each change. Review locally before considering publication. Source licence and missing operational fields limit reuse.

## Subsequent hardening run

The earlier disk limitation was resolved for the test run. Native INTEGRATION=1 python -m pytest -q passed 20 tests in 20.05 seconds with a plugin deprecation warning. Docker Compose passed 20 in 21.55 seconds. Docker used the project analysis image with PostgreSQL 16 Alpine exported and reimported as one layer under a local image name, selected through a Compose override. The unflattened image exceeded this workspace's storage. On a normal Docker host set DB_PASSWORD and MASK_KEY and run docker compose run --build --rm -e INTEGRATION=1 analysis python -m pytest -q.

After the pipeline run, python management.py generates private/dispatch.pdf with ReportLab 4.4.9. Run node workbook.mjs with @oai/artifact-tool available to regenerate private/dispatch.xlsx. These optional document builders run separately from the analysis image. Without the authoring runtime use the checked workbook. Its editable target changes the gap and achievement only. Other inputs are a fixed snapshot.

Visual checks covered the PDF page and Dispatch worksheet. PDF text totals and 16 cached scenario formulas matched the simulated aggregates. The local history check (python audit.py) screens paths and text patterns. It skips binary payloads and cannot certify confidentiality. Recheck before any distribution.
