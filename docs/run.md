# Review record
- python fetch.py and python profile_data.py verified Olist inputs. reports/profile.txt covers mapped columns. 99,441 source orders yielded 96,037 eligible retail records.
- python run.py applied sql/01–06, fitted models and generated private outputs. reports holds selected Olist summaries. See docs/models.md for assumptions and limitations.
- INTEGRATION=1 python -m pytest -q passed 12 tests in 20.34 seconds with one environment plugin deprecation warning. This included the PostgreSQL history comparison and full reporting path.
- docker compose config validated. docker build with a BuildKit certs secret pointing at the host CA bundle succeeded. docker run --rm apparel-demo python -m pytest -q passed 11 tests with database integration skipped. Compose startup exhausted local disk during analysis container creation. Full Compose execution remains unverified.
- Git history records each change. Review locally before considering publication. Source licence and missing operational fields limit reuse.
