import numpy as np


def fft_mag(x, fs):
    x = np.asarray(x, dtype=np.float32)

    N = len(x)

    X = np.fft.rfft(x)

    mag = np.abs(X)

    f = np.fft.rfftfreq(
        N,
        1 / fs
    )

    return f, mag