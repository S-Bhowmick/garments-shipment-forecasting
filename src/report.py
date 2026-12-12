import pandas as pd


def partners(p, minimum):
    p = p.copy()
    p["score"] = (100 * (p.reliability * p.resolved + 9) / (p.resolved + 10)).where(
        p.resolved >= minimum
    )
    return p.sort_values("score", ascending=False)


def management(cfg, actual, planned, queue, stale, s):
    return f"""# Dispatch review | {cfg['snapshot']}

**Observed** • Approved apparel due this month USD {planned:.2f}. Dispatched this month USD {actual:.2f}. Recent open value USD {queue.usd.sum():.2f}. Reconcile {len(stale)} stale records (USD {stale.usd.sum():.2f}) separately before relying on this estimate.

**Planning scenario** • Assumed target USD {cfg['target']}. Baseline projects USD {s.expected.iloc[0]:.2f} from observed handoffs and recent commitments only. No future bookings included. Shortfall is against this limited book. Values use {cfg['brl_per_usd']} BRL per USD. Achievement is a ratio. Low and high are simulated 5th and 95th percentiles.

{s.to_markdown(index=False,floatfmt=".3f")}

**Review** • Orders meeting the risk threshold: {int((queue.delay>=cfg['threshold']).sum())} at {cfg['threshold']:.0%} conditional delay probability or above. Probability-weighted exposure USD {queue.exposure.sum():.2f}. Check carrier scans and seller capacity in descending priority order. Investigate stale records first. Production bottlenecks cannot be confirmed. Seller and buyer queues stay private. Delay is timing risk, with no inference about loss, collection or revenue recognition.
"""
