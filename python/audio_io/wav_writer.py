import soundfile as sf

def write_wav(path, x, sr):
    sf.write(path, x, sr)