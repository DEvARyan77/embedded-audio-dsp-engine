import numpy as np


def spectral_subtraction(
    x,
    fs,
    frame=1024,
    hop=512
):
    x = np.asarray(x, dtype=np.float32)

    win = np.hanning(frame)

    noise_frames = []

    for i in range(0, min(len(x)-frame, frame*5), hop):
        noise_frames.append(
            x[i:i+frame] * win
        )

    noise_spec = np.mean(
        np.abs(np.fft.rfft(noise_frames, axis=1)),
        axis=0
    )

    out = np.zeros_like(x)

    norm = np.zeros_like(x)

    for i in range(0, len(x)-frame, hop):
        seg = x[i:i+frame] * win

        X = np.fft.rfft(seg)

        mag = np.abs(X)
        ph = np.angle(X)

        clean = np.maximum(
            mag - noise_spec,
            0
        )

        Y = clean * np.exp(1j * ph)

        y = np.fft.irfft(Y)

        out[i:i+frame] += y * win
        norm[i:i+frame] += win**2

    norm[norm == 0] = 1

    out /= norm

    return out.astype(np.float32)