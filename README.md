# Embedded Audio DSP Engine

Audio DSP pipeline prototype for embedded deployment.

## Features

- Pre-emphasis
- FIR filtering
- Spectral subtraction
- Noise gate
- Compressor
- AGC
- Voice Activity Detection
- FFT/STFT analysis
- Q15 fixed-point C++ implementation

## Stack

Python:
- algorithm prototyping
- validation
- plotting

MATLAB:
- filter design
- analysis
- verification

C++:
- embedded fixed-point implementation

## Run

### Python
```bash
python python/main.py
```

### C++
```bash
g++ src/main.cpp src/fixed_point.cpp src/filters.cpp src/dsp_engine.cpp -Iinclude -std=c++17 -O2 -o dsp.exe
dsp.exe
```

## Outputs

results/audio/

results/plots/

docs/