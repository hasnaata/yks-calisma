import sys; sys.path.insert(0, "tools")
from cizim import *

# f: [0, 5] → ℝ, f(x) = x² − 4x + 1; f(0) = 1, f(2) = −3, f(5) = 6. Görüntü kümesi [−3, 6].
fig, ax = sekil(5.4, 5.0)
eksenler(ax, x=(-2.6, 6.4), y=(-4.4, 7.4)); ax.set_aspect(0.62)
ax.set_xticks(range(-2, 7)); ax.set_yticks(range(-4, 8))
ax.set_xticklabels([str(t) if t in (2, 5) else "" for t in range(-2, 7)])
ax.set_yticklabels(["" for t in range(-4, 8)])
xs = np.linspace(-0.45, 5.3, 300); ax.plot(xs, xs**2 - 4*xs + 1, color=CIZGI, lw=1.6)
xs = np.linspace(0, 5, 300); ax.plot(xs, xs**2 - 4*xs + 1, color=MAVI, lw=2.8)
nokta(ax, 0, 1, renk=MAVI); nokta(ax, 5, 6, renk=MAVI); nokta(ax, 2, -3, renk=KIRMIZI)
for (x, y) in ((5, 6), (2, -3)):
    ax.plot([0, x], [y, y], ":", color=SOLUK, lw=1.2)
ax.plot([5, 5], [0, 6], ":", color=SOLUK, lw=1.2)
ax.plot([-1.3, -1.3], [-3, 6], color=YESIL, lw=5, solid_capstyle="butt")
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
ax.text(-1.5, 6, "6", ha="right", va="center", fontsize=13, color=YESIL)
ax.text(-1.5, -3, "−3", ha="right", va="center", fontsize=13, color=YESIL)
ax.text(0.2, 1.3, "(0, 1)", color=MAVI, fontsize=12, bbox=kutu)
ax.text(5.15, 6.3, "(5, 6)", color=MAVI, fontsize=12, ha="right", va="bottom", bbox=kutu)
ax.text(2.2, -3.9, "(2, −3)", color=KIRMIZI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
