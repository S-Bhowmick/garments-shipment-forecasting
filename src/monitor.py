from src.orders import cols


def drift(train, test):
    shift = (test[cols].mean() - train[cols].mean()) / train[cols].std().replace(
        0, float("nan")
    )
    return shift.to_frame("standardized_difference").assign(review=shift.abs() > 0.5)


def record(path, cfg, scores, source):
    import hashlib, json, datetime, subprocess

    digest = hashlib.sha256(
        source.sort_values("id").to_csv(index=False).encode()
    ).hexdigest()
    rev = (
        subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip()
        if __import__("shutil").which("git")
        else ""
    )
    with open(path, "a") as log:
        print(
            json.dumps(
                dict(
                    time=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    revision=rev,
                    config=cfg,
                    data=digest,
                    rows=len(source),
                    missing=int(source.sent.isna().sum()),
                    scores=json.loads(scores.to_json(orient="records")),
                )
            ),
            file=log,
        )
