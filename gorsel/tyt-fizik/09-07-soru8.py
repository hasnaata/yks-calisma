import sys; sys.path.insert(0, "tools")
from cizim import *

# Soru 8: P dalgası kaydın 14. saniyesinde, S dalgası 22. saniyesinde gelir (fark 8 s).
rng = np.random.default_rng(7)
t = np.linspace(0, 40, 4000)
y = 0.04 * rng.standard_normal(t.size)
def paket(t0, A, f, sonum):
    m = t >= t0
    return np.where(m, A * np.exp(-(t - t0) / sonum) * np.sin(2 * np.pi * f * (t - t0)) * (1 - np.exp(-(t - t0) / 0.3)), 0)
y += paket(14, 0.6, 3.0, 3.5) + paket(22, 1.7, 1.6, 4.5)
fig, ax = sekil(6, 3.0)
ax.plot(t, y, color=MAVI, lw=1.0)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.set_yticks([]); ax.set_xlim(0, 36); ax.set_ylim(-2.2, 3.1)
ax.set_xticks(range(0, 37, 4)); ax.set_xticks(range(0, 37, 2), minor=True)
ax.grid(True, which="both", axis="x", color=CIZGI, lw=0.6); ax.set_axisbelow(True)
ax.set_xlabel("Kayıt başladıktan sonra geçen süre (s)")
ax.annotate("P", xy=(14, 0.85), xytext=(14, 2.55), ha="center", color=KIRMIZI, fontsize=13, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4))
ax.annotate("S", xy=(22, 2.0), xytext=(22, 2.75), ha="center", va="center", color=KIRMIZI, fontsize=13, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4))
kaydet(fig, __file__)
