# DSP Theory

## Sampling

Nyquist:

fs ≥ 2fmax

---

## FFT

DFT:

X[k] = Σ x[n]e^(-j2πkn/N)

FFT computes efficiently:

O(N log N)

---

## FIR

Output:

y[n] = Σ h[k]x[n-k]

Stable:
Yes

Linear phase:
Possible

---

## Fixed-point DSP

Q15:

value = integer / 32768

Example:

16384 → 0.5

Multiply:

(16384 × 16384) >> 15 = 8192

→ 0.25

---

## Voice Activity Detection

Speech decision:

speech / silence

Features:
- Energy
- ZCR
- Spectral behavior