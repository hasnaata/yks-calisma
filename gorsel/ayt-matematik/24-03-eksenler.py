import sys; sys.path.insert(0, "tools")
from cizim import *

# A(4, 2): x eksenine göre (4, −2), y eksenine göre (−4, 2), orijine göre (−4, −2), y = x'e göre (2, 4).
fig, ax = sekil(5.6, 5.2)
eksenler(ax, x=(-5.6, 5.8), y=(-3.6, 5.6))
ax.set_aspect("equal"); ax.set_xticks(range(-5, 6)); ax.set_xticklabels([]); ax.set_yticks(range(-3, 6)); ax.set_yticklabels([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
t = np.array([-3.5, 5.4]); ax.plot(t, t, color=SARI, lw=1.6, ls="--")
ax.text(4.3, 5.25, "y = x", color=SARI, fontsize=12, bbox=kutu)
ax.plot([4, 4], [2, -2], ":", color=KIRMIZI, lw=1.4); ax.plot([4, -4], [2, 2], ":", color=YESIL, lw=1.4)
ax.plot([4, 2], [2, 4], ":", color=SARI, lw=1.4); ax.plot([4, -4], [2, -2], ":", color=SOLUK, lw=1.2)
nokta(ax, 4, 2, renk=MAVI); ax.text(4.2, 1.6, "A(4, 2)", color=MAVI, fontsize=12, bbox=kutu)
nokta(ax, 4, -2, renk=KIRMIZI); ax.text(4.2, -2.6, "x eks.: (4, −2)", color=KIRMIZI, fontsize=11, ha="center", bbox=kutu)
nokta(ax, -4, 2, renk=YESIL); ax.text(-4, 2.4, "y eks.: (−4, 2)", color=YESIL, fontsize=11, ha="center", bbox=kutu)
nokta(ax, -4, -2, renk=SOLUK); ax.text(-4, -2.65, "orijin: (−4, −2)", color=SOLUK, fontsize=11, ha="center", bbox=kutu)
nokta(ax, 2, 4, renk=SARI); ax.text(1.8, 4.25, "y = x: (2, 4)", color=SARI, fontsize=11, ha="right", bbox=kutu)
kaydet(fig, __file__)
