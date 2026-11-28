import numpy as np
import matplotlib.pyplot as plt

Z0 = 50.0
f0 = 100e6
R_load = 20.0
L_load = 23.87e-9
C_p = 39e-12
L_s = 15.1e-9

freqs = np.logspace(7, 9, 1000)
w = 2 * np.pi * freqs

def rf_metrics(z_in):
    gamma = (z_in - Z0) / (z_in + Z0)
    mag = np.abs(gamma)
    rl = -20 * np.log10(np.clip(mag, 1e-12, 1.0))
    vswr = (1 + mag) / np.clip(1 - mag, 1e-12, None)
    return rl, vswr

def z_unmatched(w):
    return R_load + 1j * w * L_load

def z_matched(w, cp=C_p, ls=L_s):
    z_branch = 1j * w * ls + R_load + 1j * w * L_load
    y = 1 / z_branch + 1j * w * cp
    return 1 / y

rl_unm, vswr_unm = rf_metrics(z_unmatched(w))
rl_mat, vswr_mat = rf_metrics(z_matched(w))
rl_p, _ = rf_metrics(z_matched(w, C_p * 1.05, L_s * 1.05))
rl_m, _ = rf_metrics(z_matched(w, C_p * 0.95, L_s * 0.95))

idx = np.argmin(np.abs(freqs - f0))
print("=== Results at 100 MHz ===")
print(f"Unmatched RL: {rl_unm[idx]:.2f} dB | VSWR: {vswr_unm[idx]:.2f}")
print(f"Matched RL:   {rl_mat[idx]:.2f} dB | VSWR: {vswr_mat[idx]:.2f}")
print(f"+5% tol RL:   {rl_p[idx]:.2f} dB")
print(f"-5% tol RL:   {rl_m[idx]:.2f} dB")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
ax1.semilogx(freqs/1e6, rl_unm, "--", label="Unmatched")
ax1.semilogx(freqs/1e6, rl_mat, label="Matched (L-network)")
ax1.fill_between(freqs/1e6, np.minimum(rl_m, rl_p), np.maximum(rl_m, rl_p),
                 alpha=0.2, label="+/-5% tolerance")
ax1.axvline(100, ls=":", color="k")
ax1.set_ylabel("Return loss (dB)")
ax1.set_title("50-ohm RF impedance matching")
ax1.grid(True, which="both", alpha=0.3)
ax1.legend()

ax2.semilogx(freqs/1e6, np.clip(vswr_unm, 1, 10), "--", label="Unmatched")
ax2.semilogx(freqs/1e6, np.clip(vswr_mat, 1, 10), label="Matched")
ax2.axvline(100, ls=":", color="k")
ax2.set_xlabel("Frequency (MHz)")
ax2.set_ylabel("VSWR")
ax2.set_ylim(1, 10)
ax2.grid(True, which="both", alpha=0.3)
ax2.legend()

plt.tight_layout()
plt.savefig("rf_matching_plot.png", dpi=200)
plt.show()