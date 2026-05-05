import numpy as np


def snr_db(signal, noise):
    signal = np.asarray(signal, dtype=np.float64)
    noise = np.asarray(noise, dtype=np.float64)

    ps = np.mean(signal**2) + 1e-12
    pn = np.mean(noise**2) + 1e-12

    return 10 * np.log10(ps / pn)