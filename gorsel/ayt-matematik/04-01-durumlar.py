import sys; sys.path.insert(0, "tools")
from cizim import *

# y = x² + 1 ve y = 2x + k: Δ = 4k. k = 1 iki nokta (0, 1) ve (2, 5), k = 0 teğet (1, 2), k = −2 kesişim yok.
fig, axs = plt.subplots(1, 3, figsize=(6.5, 3.1))
for ax, kk, ad in zip(axs, (1, 0, -2), ("k = 1: Δ > 0\niki çözüm", "k = 0: Δ = 0\ntek çözüm", "k = −2: Δ < 0\nçözüm yok")):
    eksenler(ax, x=(-2.4, 3.2), y=(-2.6, 6.2)); ax.set_aspect("equal")
    ax.set_xticks(range(-2, 4)); ax.set_yticks(range(-2, 7)); ax.set_xticklabels([]); ax.set_yticklabels([])
    xs = np.linspace(-2.05, 2.05, 200); ax.plot(xs, xs**2 + 1, color=MAVI)
    xs = np.linspace(-2.3, 3.1, 50); ax.plot(xs, 2 * xs + kk, color=KIRMIZI)
    if kk == 1:
        for r in (0, 2): nokta(ax, r, r**2 + 1, renk=YESIL)
    if kk == 0: nokta(ax, 1, 2, renk=YESIL)
    ax.set_title(ad, fontsize=10.5, pad=22)
fig.tight_layout(w_pad=0.6)
kaydet(fig, __file__)
