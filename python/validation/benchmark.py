import time


def benchmark(fn, *args, **kwargs):
    t1 = time.time()

    out = fn(*args, **kwargs)

    t2 = time.time()

    return out, t2 - t1