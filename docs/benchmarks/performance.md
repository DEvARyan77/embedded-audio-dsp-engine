# Benchmark Report

## Python

Pipeline:
- Pre-emphasis
- FIR
- Spectral subtraction
- Noise gate
- Compressor
- AGC
- VAD

### Metrics

Input SNR: 10 dB

Current output SNR depends on tuning.

---

## C++

### Fixed-point

Q15:
1 sign bit + 15 fractional bits

Operations:
- Saturating add
- Saturating subtract
- Saturating multiply

---

### FIR

64 tap circular buffer.

Complexity:

O(N)

Deterministic execution.

No dynamic allocation.