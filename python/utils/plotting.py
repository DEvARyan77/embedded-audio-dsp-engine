import matplotlib.pyplot as plt

def save_waveform(x, path):
    plt.figure(figsize=(12,4))
    plt.plot(x)
    plt.title("Waveform")
    plt.savefig(path)
    plt.close()

def save_fft(freqs, mag, path):
    plt.figure(figsize=(12,4))
    plt.plot(freqs, mag)
    plt.title("FFT")
    plt.savefig(path)
    plt.close()