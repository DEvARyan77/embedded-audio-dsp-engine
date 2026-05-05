import numpy as np


def add_awgn(x, snr_target_db=10):
    x = np.asarray(x, dtype=np.float32)

    signal_power = np.mean(x**2)

    noise_power = (
        signal_power /
        (10**(snr_target_db / 10))
    )

    noise = np.random.normal(
        0,
        np.sqrt(noise_power),
        len(x)
    )

    y = x + noise

    y = np.clip(
        y,
        -1.0,
        1.0
    )

    return y.astype(np.float32)