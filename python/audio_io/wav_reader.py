import soundfile as sf
import numpy as np

def read_wav(path):
    x, sr = sf.read(path)

    if x.ndim > 1:
        x = np.mean(x, axis=1)

    x = x.astype(np.float32)

    peak = np.max(np.abs(x))
    if peak > 0:
        x /= peak

    return x, sr