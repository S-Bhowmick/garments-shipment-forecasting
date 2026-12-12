import os, pytest, pandas as pd
from pathlib import Path

pytestmark = pytest.mark.skipif(
    os.getenv("INTEGRATION") != "1",
    reason="Needs dedicated PostgreSQL schema and public data",
)


def test_pipeline():
    from run import run
    import psycopg2

    run()
    with psycopg2.connect(os.environ["DATABASE_URL"]) as db, db.cursor() as cur:
        cur.execute(
            "select count(*) from apparel.features f where experience<>(select count(*) from apparel.orders h where h.seller=f.seller and h.sent<f.approved)"
        )
        assert cur.fetchone() == (0,)
        cur.execute(
            "select count(*) from apparel.features where experience=0 and prior=.1"
        )
        assert cur.fetchone()[0] > 0
    t = pd.read_csv("private/predictions.csv")
    assert t.risk.between(0, 1).all() and (t.upper >= t.lower).all()
    s = pd.read_csv("private/simulations.csv").pivot(
        index="id", columns="case", values="within"
    )
    assert (s.optimistic >= s.baseline).all() and (s.baseline >= s.pessimistic).all()
    assert "shortfall" in Path("private/summary/management.md").read_text()
    assert len(pd.read_csv("private/unresolved.csv")) > 0
