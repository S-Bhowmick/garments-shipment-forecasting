def remaining(ordered, shipped, canceled=0):
    if min(ordered,shipped,canceled)<0 or shipped+canceled>ordered:
        raise ValueError("Invalid allocation")
    return ordered-shipped-canceled

def progress(value):
    if value is not None and not 0<=value<=1:
        raise ValueError("Invalid progress")
    return value
