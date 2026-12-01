import sys; sys.path.insert(0, "tools")
from cizim import *

# ΔL = L0·λ·ΔT. X: 1 m, λ = 2,4·10^-5; Y: 1 m, λ = 1,2·10^-5; Z: 3 m, λ = 1,2·10^-5 (ΔL mm cinsinden)
fig, ax = sekil(5.6, 4.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
dT = np.array([0, 100])
cubuk = [("X", 1, 2.4e-5, KIRMIZI), ("Y", 1, 1.2e-5, MAVI), ("Z", 3, 1.2e-5, YESIL)]
for ad, L0, lam, renk in cubuk:
    dL = L0 * lam * dT * 1000
    ax.plot(dT, dL, color=renk)
    ax.text(102, dL[-1], ad, color=renk, fontsize=14, va="center", fontweight="bold")
ax.set_xlim(0, 112); ax.set_ylim(0, 4.2)
ax.set_xticks([0, 50, 100]); ax.set_yticks([0, 1.2, 2.4, 3.6])
ax.set_yticklabels(["0", "1,2", "2,4", "3,6"])
ax.grid(True, color=CIZGI, linewidth=0.6, alpha=0.7); ax.set_axisbelow(True)
ax.set_xlabel("Sıcaklık değişimi ΔT (°C)"); ax.set_ylabel("Boydaki uzama ΔL (mm)")
ax.text(3, 3.95, "X: 1 m, λ büyük    Y: 1 m, λ küçük    Z: 3 m, λ küçük", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
