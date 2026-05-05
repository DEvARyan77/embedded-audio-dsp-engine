# Embedded Audio DSP Engine Architecture

## Pipeline

Input WAV
↓
Noise Injection
↓
Pre-emphasis
↓
FIR Low-pass Filtering
↓
Spectral Subtraction
↓
Noise Gate
↓
Dynamic Compressor
↓
Automatic Gain Control
↓
Voice Activity Detection
↓
Processed Output

---

## Embedded Port

Python Prototype
↓
Algorithm Validation
↓
Q15 Fixed-point Conversion
↓
C++ DSP Engine
↓
Embedded Deployment

---

## Core Modules

### Pre-emphasis
y[n] = x[n] - αx[n-1]

α = 0.97

---

### FIR

64 tap circular-buffer implementation.

---

### Spectral subtraction

Magnitude-domain noise suppression.

---

### AGC

Adaptive amplitude normalization.

---

### VAD

Features:
- Short-time energy
- Zero crossing rate
- Adaptive threshold
- Hangover smoothing