import psycopg2, io, os, pandas as pd
from pathlib import Path


def build(frame):
    con = psycopg2.connect(os.environ["DATABASE_URL"])
    with con, con.cursor() as cur:
        for path in sorted(Path("sql").glob("*.sql")):
            cur.execute(path.read_text())
            if path.name == "01.sql":
                cur.execute("TRUNCATE apparel.orders")
                buf = io.StringIO()
                frame.to_csv(buf, index=False, header=False)
                buf.seek(0)
                cur.copy_expert("COPY apparel.orders FROM STDIN CSV", buf)
                cur.execute("ANALYZE apparel.orders")
        result = []
        for view in ["features", "monthly", "partners"]:
            cur.execute("SELECT * FROM apparel." + view)
            result.append(
                pd.DataFrame.from_records(
                    cur.fetchall(),
                    columns=[c.name for c in cur.description],
                    coerce_float=True,
                )
            )
    con.close()
    return result
