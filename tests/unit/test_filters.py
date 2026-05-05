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

from pipeline.pre_emphasis import pre_emphasis
from pipeline.fir_filter import fir_lowpass


def test_pre_emphasis():
    x = np.array(
        [1, 2, 3, 4],
        dtype=np.float32
    )

    y = pre_emphasis(x)

    assert len(y) == len(x)


def test_fir():
    x = np.random.randn(4096).astype(np.float32)

    y = fir_lowpass(x)

    assert len(y) == len(x)


print("unit filter tests passed")