from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA_RAW = ROOT / "data" / "raw"
RESULTS_AUDIO = ROOT / "results" / "audio"
RESULTS_PLOTS = ROOT / "results" / "plots"

SAMPLE_RATE = 48000

PRE_EMPHASIS_ALPHA = 0.95
AGC_TARGET_RMS = 0.1

for p in [DATA_RAW, RESULTS_AUDIO, RESULTS_PLOTS]:
    p.mkdir(parents=True, exist_ok=True)