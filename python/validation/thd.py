import numpy as np


def thd(x, fs, fundamental):
    x = np.asarray(x, dtype=np.float64)

    X = np.abs(np.fft.rfft(x))

    f = np.fft.rfftfreq(
        len(x),
        1 / fs
    )

    idx = np.argmin(
        np.abs(f - fundamental)
    )

    fundamental_mag = X[idx]

    harmonic_power = 0

    for k in range(2, 6):
        fk = k * fundamental

        if fk > fs / 2:
            break

        i = np.argmin(np.abs(f - fk))
        harmonic_power += X[i] ** 2

    return (
        np.sqrt(harmonic_power) /
        (fundamental_mag + 1e-12)
    )