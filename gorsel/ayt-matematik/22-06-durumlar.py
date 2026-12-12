import sys; sys.path.insert(0, "tools")
from cizim import *

# d1: x + 2y − 4 = 0 her panelde mavi. Çakışık: 2x + 4y − 8 = 0; paralel: 2x + 4y + 6 = 0; kesişen: x − y − 1 = 0, kesim (2, 1).
fig, axs = plt.subplots(1, 3, figsize=(6.5, 2.6))
xs = np.array([-2.5, 4.5])
basliklar = ["Çakışık", "Paralel", "Kesişen"]
for ax, b in zip(axs, basliklar):
    eksenler(ax, x=(-2.6, 4.6), y=(-3.2, 3.6), izgara=False)
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(b, fontsize=13, color=YAZI, pad=24)
ax = axs[0]
ax.plot(xs, (4 - xs) / 2, color=MAVI, lw=5, alpha=0.35)
ax.plot(xs, (4 - xs) / 2, color=YESIL, lw=2, ls="--")
ax.text(0.5, -0.04, "ortak nokta: sonsuz", fontsize=10, color=SOLUK, ha="center", va="top", transform=ax.transAxes)
ax = axs[1]
ax.plot(xs, (4 - xs) / 2, color=MAVI)
ax.plot(xs, (-6 - 2 * xs) / 4, color=YESIL)
ax.text(0.5, -0.04, "ortak nokta: yok", fontsize=10, color=SOLUK, ha="center", va="top", transform=ax.transAxes)
ax = axs[2]
ax.plot(xs, (4 - xs) / 2, color=MAVI)
ax.plot(xs, xs - 1, color=YESIL)
nokta(ax, 2, 1, renk=KIRMIZI)
ax.text(2.2, 1.35, "(2, 1)", fontsize=11, color=KIRMIZI)
ax.text(0.5, -0.04, "ortak nokta: bir", fontsize=10, color=SOLUK, ha="center", va="top", transform=ax.transAxes)
fig.tight_layout()
kaydet(fig, __file__)
