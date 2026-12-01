import sys; sys.path.insert(0, "tools")
from cizim import *
rng = np.random.default_rng(3)
fig, axs = plt.subplots(2, 1, figsize=(6.2, 3.8), sharex=True)
for ax, ad, tp, ts in ((axs[0], "K istasyonu", 5, 15), (axs[1], "L istasyonu", 10, 35)):
    t = np.linspace(0, 40, 4000)
    y = 0.05 * rng.standard_normal(t.size)
    y += np.where(t >= tp, 0.35 * np.sin(2 * np.pi * 2.2 * (t - tp)) * np.exp(-(t - tp) / 6), 0)
    y += np.where(t >= ts, 0.9 * np.sin(2 * np.pi * 1.3 * (t - ts)) * np.exp(-(t - ts) / 5), 0)
    ax.plot(t, y, color=YAZI, lw=0.8)
    for x, h in ((tp, "P"), (ts, "S")):
        ax.annotate(h, xy=(x, 0.15), xytext=(x, 1.25), ha="center", fontsize=12, color=KIRMIZI,
                    arrowprops=dict(arrowstyle="-|>", color=KIRMIZI, lw=1.4))
    ax.set_ylim(-1.1, 1.6); ax.set_yticks([])
    ax.text(0.3, 1.25, ad, fontsize=12, va="center")
    ax.set_xticks(range(0, 41, 5)); ax.set_xticks(range(0, 41), minor=True)
    ax.grid(True, which="major", color=CIZGI, lw=0.8); ax.grid(True, which="minor", color=CIZGI, lw=0.3)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.set_xlim(0, 40)
axs[1].set_xlabel("Kayıt başladıktan sonra geçen süre (s)")
fig.tight_layout()
kaydet(fig, __file__)
