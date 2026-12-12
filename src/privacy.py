import hmac, os


def mask(value):
    key = os.environ["MASK_KEY"].encode()
    if len(key) < 16:
        raise ValueError("Set MASK_KEY to at least 16 bytes")
    return hmac.digest(key, str(value).encode(), "sha256").hex()[:24]
