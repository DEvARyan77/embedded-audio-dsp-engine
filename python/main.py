import os
import sys
import numpy as np
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(ROOT)

from audio_io.wav_reader import read_wav
from audio_io.wav_writer import write_wav

from pipeline.pre_emphasis import pre_emphasis
from pipeline.fir_filter import fir_lowpass
from pipeline.spectral_subtraction import spectral_subtraction
from pipeline.noise_gate import noise_gate
from pipeline.compressor import compressor
from pipeline.agc import agc
from pipeline.fft_analysis import fft_mag
from pipeline.vad import VAD

from validation.add_noise import add_awgn
from validation.snr import snr_db


PROJECT_ROOT = os.path.dirname(ROOT)

RAW_DIR = os.path.join(PROJECT_ROOT, "data", "raw")
RESULT_AUDIO = os.path.join(PROJECT_ROOT, "results", "audio")
RESULT_PLOTS = os.path.join(PROJECT_ROOT, "results", "plots")
RESULT_REPORTS = os.path.join(PROJECT_ROOT, "results", "reports")

os.makedirs(RESULT_AUDIO, exist_ok=True)
os.makedirs(RESULT_PLOTS, exist_ok=True)
os.makedirs(RESULT_REPORTS, exist_ok=True)


def save_waveform(clean, noisy, processed):
    plt.figure(figsize=(16, 8))

    N = min(5000, len(clean))

    plt.plot(clean[:N], label="clean")
    plt.plot(noisy[:N], label="noisy", alpha=0.7)
    plt.plot(processed[:N], label="processed", alpha=0.8)

    plt.title("Waveform Comparison")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.tight_layout()

    path = os.path.join(
        RESULT_PLOTS,
        "waveform.png"
    )

    plt.savefig(path, dpi=150)
    plt.close()


def save_fft(clean, noisy, processed, fs):
    fc, mc = fft_mag(clean, fs)
    fn, mn = fft_mag(noisy, fs)
    fp, mp = fft_mag(processed, fs)

    plt.figure(figsize=(16, 8))

    plt.semilogx(fc, mc, label="clean")
    plt.semilogx(fn, mn, label="noisy")
    plt.semilogx(fp, mp, label="processed")

    plt.title("FFT Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.legend()
    plt.tight_layout()

    path = os.path.join(
        RESULT_PLOTS,
        "fft.png"
    )

    plt.savefig(path, dpi=150)
    plt.close()


def save_vad_plot(audio, mask):
    frame = 512

    timeline = np.repeat(mask, frame)

    L = min(len(audio), len(timeline))

    plt.figure(figsize=(16, 6))

    plt.plot(audio[:L], label="audio")
    plt.plot(
        timeline[:L] * np.max(np.abs(audio)),
        linewidth=2,
        label="vad"
    )

    plt.title("Voice Activity Detection")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.legend()
    plt.tight_layout()

    path = os.path.join(
        RESULT_PLOTS,
        "vad_timeline.png"
    )

    plt.savefig(path, dpi=150)
    plt.close()


def save_report(in_snr, out_snr, speech_ratio):
    report = os.path.join(
        RESULT_REPORTS,
        "report.txt"
    )

    with open(report, "w") as f:
        f.write("Embedded Audio DSP Report\n")
        f.write("=========================\n\n")
        f.write(f"Input SNR  : {in_snr:.2f} dB\n")
        f.write(f"Output SNR : {out_snr:.2f} dB\n")
        f.write(
            f"Improvement: {out_snr-in_snr:.2f} dB\n"
        )
        f.write(
            f"Speech detected: {speech_ratio:.2f}%\n"
        )


def main():
    wav_path = os.path.join(
        RAW_DIR,
        "input.wav"
    )

    x, fs = read_wav(wav_path)

    print(
        f"Loaded: {len(x)} samples @ {fs} Hz"
    )

    noisy = add_awgn(x, 10)

    write_wav(
        os.path.join(
            RESULT_AUDIO,
            "noisy.wav"
        ),
        noisy,
        fs
    )

    y = pre_emphasis(noisy)
    y = fir_lowpass(y)
    y = spectral_subtraction(y, fs)
    y = noise_gate(y)
    y = compressor(y)
    y = agc(y)

    write_wav(
        os.path.join(
            RESULT_AUDIO,
            "processed.wav"
        ),
        y,
        fs
    )

    vad = VAD()

    mask, energies, zcrs = vad.detect(y)

    speech_ratio = (
        np.mean(mask) * 100.0
    )

    in_snr = snr_db(x, noisy - x)
    out_snr = snr_db(x, y - x)

    print()
    print(
        f"Input SNR  : {in_snr:.2f} dB"
    )
    print(
        f"Output SNR : {out_snr:.2f} dB"
    )
    print(
        f"Improvement: {out_snr-in_snr:.2f} dB"
    )
    print(
        f"Speech detected: {speech_ratio:.2f}%"
    )

    save_waveform(x, noisy, y)
    save_fft(x, noisy, y, fs)
    save_vad_plot(y, mask)
    save_report(
        in_snr,
        out_snr,
        speech_ratio
    )

    print()
    print("Done")


if __name__ == "__main__":
    main()