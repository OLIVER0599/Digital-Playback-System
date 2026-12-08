#!/usr/bin/env python3
"""Sallen-Key low-pass: theory vs my bench sweep. Needs numpy + matplotlib."""
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

R1 = R2 = 330.0
C1, C2 = 220e-9, 100e-9            # C1: node A to output, C2: pin 3 to ground
f0 = 1 / (2*np.pi*np.sqrt(R1*R2*C1*C2))
Q  = np.sqrt(R1*R2*C1*C2) / (C2*(R1+R2))

def H(f):
    s = 2j*np.pi*f
    return 1 / (1 + s*C2*(R1+R2) + s*s*R1*R2*C1*C2)

# Bench sweep: 1.6 V p-p sine in, output read from the scope (V p-p)
VIN = 1.6
meas = {1e3: 1.7, 4e3: 1.0, 8e3: 0.40, 16e3: 0.064}

f = np.logspace(2.3, 4.7, 400)
fig, ax = plt.subplots(figsize=(8, 4.6))
ax.semilogx(f, 20*np.log10(abs(H(f))), label=f"theory (f0 = {f0/1e3:.2f} kHz, Q = {Q:.2f})")
mf = np.array(list(meas)); mg = np.array([v/VIN for v in meas.values()])
ax.semilogx(mf, 20*np.log10(mg), "o", ms=8, label="measured")
ax.axhline(-3, color="grey", lw=.8, ls=":")
ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("gain (dB)"); ax.set_ylim(-45, 6); ax.grid(True, which="both", alpha=.3)
ax.set_title("Lab 4 low-pass filter: theory vs bench sweep"); ax.legend()
fig.tight_layout(); fig.savefig("../docs/diagrams/lpf_bode.png", dpi=140)

print(f"f0 = {f0:.0f} Hz, Q = {Q:.3f}")
print("f_Hz, measured_gain, theory_gain")
for fr, v in meas.items():
    print(f"{fr:.0f}, {v/VIN:.3f}, {abs(H(fr)):.3f}")
