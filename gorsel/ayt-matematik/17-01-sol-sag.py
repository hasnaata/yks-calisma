import sys; sys.path.insert(0, "tools")
from cizim import *

# x < 2: f(x) = x/2 + 2 (soldan 3'e yaklaşır); x ≥ 2: f(x) = 1 + (x − 2)²/4 (sağdan 1'e), f(2) = 1.
fig, ax = sekil(5.6, 4.0)
eksenler(ax, x=(-1.5, 5.5), y=(-0.8, 4.6))
ax.set_aspect("equal")
ax.set_xticks([2]); ax.set_xticklabels(["2"]); ax.set_yticks([1, 3]); ax.set_yticklabels(["1", "3"])
x1 = np.linspace(-1.5, 2, 100); ax.plot(x1, x1 / 2 + 2, color=SOLUK)
x2 = np.linspace(2, 5.2, 100); ax.plot(x2, 1 + (x2 - 2) ** 2 / 4, color=SOLUK)
nokta(ax, 2, 3, renk=YAZI, dolu=False); nokta(ax, 2, 1, renk=YAZI)
ax.plot([0, 2], [3, 3], ":", color=KIRMIZI, lw=1.3); ax.plot([0, 2], [1, 1], ":", color=MAVI, lw=1.3)
ax.plot([2, 2], [0, 3], ":", color=SOLUK, lw=1.1)
# yaklaşım okları eğri üzerinde
ax.annotate("", xy=(1.85, 1.85 / 2 + 2 + 0.05), xytext=(0.6, 0.6 / 2 + 2 + 0.05), arrowprops=dict(arrowstyle="->", color=KIRMIZI, lw=2.2))
ax.annotate("", xy=(2.2, 1 + 0.04 / 4 + 0.08), xytext=(3.4, 1 + 1.96 / 4 + 0.08), arrowprops=dict(arrowstyle="->", color=MAVI, lw=2.2))
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
ax.text(-1.4, 3.75, "soldan limit 3", color=KIRMIZI, fontsize=12, bbox=kutu)
ax.text(3.0, 0.25, "sağdan limit 1", color=MAVI, fontsize=12, bbox=kutu)
ax.text(3.7, 2.7, "f", color=SOLUK, fontsize=15, fontweight="bold")
kaydet(fig, __file__)
