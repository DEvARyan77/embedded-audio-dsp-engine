import numpy as np


class VAD:
    def __init__(
        self,
        frame_size=1024,
        hop=512,
        energy_factor=3.0,
        zcr_limit=0.25,
        hangover=6
    ):
        self.frame_size = frame_size
        self.hop = hop
        self.energy_factor = energy_factor
        self.zcr_limit = zcr_limit
        self.hangover = hangover

    def frame_signal(self, x):
        frames = []

        for i in range(
            0,
            len(x) - self.frame_size,
            self.hop
        ):
            frames.append(
                x[i:i+self.frame_size]
            )

        return np.array(frames)

    def energy(self, frame):
        return np.mean(frame**2)

    def zcr(self, frame):
        signs = np.sign(frame)
        return np.mean(
            np.abs(np.diff(signs))
        ) / 2

    def detect(self, x):
        frames = self.frame_signal(x)

        energies = np.array(
            [self.energy(f) for f in frames]
        )

        zcrs = np.array(
            [self.zcr(f) for f in frames]
        )

        noise_floor = np.percentile(
            energies,
            20
        )

        threshold = (
            noise_floor *
            self.energy_factor
        )

        raw = (
            (energies > threshold) &
            (zcrs < self.zcr_limit)
        ).astype(int)

        # hangover smoothing
        smooth = raw.copy()
        hold = 0

        for i in range(len(raw)):
            if raw[i] == 1:
                hold = self.hangover
                smooth[i] = 1
            else:
                if hold > 0:
                    smooth[i] = 1
                    hold -= 1

        return smooth, energies, zcrs