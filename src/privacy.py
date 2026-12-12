import hmac, os


def mask(value):
    return hmac.digest(
        os.environ["MASK_KEY"].encode(), str(value).encode(), "sha256"
    ).hex()[:24]
