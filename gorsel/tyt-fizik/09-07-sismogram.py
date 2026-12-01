import sys; sys.path.insert(0, "tools")
from cizim import *

# Örnek sismogram: P dalgası 30. saniyede, S dalgası 45. saniyede gelir (fark 15 s).
# Gerçek bir kayıt değildir; genlikler temsilîdir.
rng = np.random.default_rng(3)
t = np.linspace(0, 80, 4000)
y = 0.04 * rng.standard_normal(t.size)
def paket(t0, A, f, sonum):
    m = t >= t0
    return np.where(m, A * np.exp(-(t - t0) / sonum) * np.sin(2 * np.pi * f * (t - t0)) * (1 - np.exp(-(t - t0) / 0.6)), 0)
y += paket(30, 0.55, 1.6, 6) + paket(45, 1.5, 0.9, 7) + paket(56, 2.3, 0.45, 9)
fig, ax = sekil(6, 3.2)
ax.plot(t, y, color=MAVI, lw=1.0)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.set_yticks([]); ax.set_xlim(0, 80); ax.set_ylim(-3, 3.3)
ax.set_xticks(range(0, 81, 10)); ax.set_xlabel("Depremden sonra geçen süre (s)")
ax.vlines([30, 45], -3, 2.85, color=KIRMIZI, lw=1.2, ls="--")
ax.text(30, 3.05, "P gelir", color=KIRMIZI, ha="center", fontsize=11)
ax.text(45, 3.05, "S gelir", color=KIRMIZI, ha="center", fontsize=11)
ax.text(64, 2.6, "yüzey dalgaları", color=SOLUK, ha="center", fontsize=11)
ax.annotate("", xy=(45, -2.6), xytext=(30, -2.6), arrowprops=dict(arrowstyle="<|-|>", color=YAZI, lw=1.4))
ax.text(37.5, -2.45, "Δt = 15 s", ha="center", va="bottom", fontsize=11, bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))
kaydet(fig, __file__)
