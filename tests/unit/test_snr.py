import numpy as np
import sys
import os

sys.path.append(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "..",
        "python"
    )
)

from validation.snr import snr_db


sig = np.ones(1000)
noise = 0.1 * np.random.randn(1000)

print(
    "SNR:",
    snr_db(sig, noise)
)