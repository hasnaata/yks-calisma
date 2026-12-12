import sys; sys.path.insert(0, "tools")
from cizim import *

# d1: 2x − y + 3 = 0, merkez A(1, 2), d2: 2x − y − 3 = 0. B(0, 3) ∈ d1 -> C(2, 1) ∈ d2.
fig, ax = sekil(5.2, 4.8)
eksenler(ax, x=(-2.6, 4.6), y=(-2.6, 5.6))
ax.set_aspect("equal"); ax.set_xticks(range(-2, 5)); ax.set_xticklabels([]); ax.set_yticks(range(-2, 6)); ax.set_yticklabels([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
x1 = np.array([-2.5, 1.2]); ax.plot(x1, 2 * x1 + 3, color=MAVI)
x2 = np.array([0.0, 3.9]); ax.plot(x2, 2 * x2 - 3, color=YESIL)
ax.text(-2.4, 1.0, "d₁", color=MAVI, fontsize=14, fontweight="bold")
ax.text(3.0, 4.0, "d₂", color=YESIL, fontsize=14, fontweight="bold")
ax.plot([0, 2], [3, 1], "--", color=SOLUK, lw=1.5)
nokta(ax, 0, 3, renk=MAVI); ax.text(-0.25, 3.35, "B(0, 3)", color=MAVI, fontsize=12, ha="right", bbox=kutu)
nokta(ax, 1, 2, renk=KIRMIZI); ax.text(1.25, 2.25, "A(1, 2)", color=KIRMIZI, fontsize=12, bbox=kutu)
nokta(ax, 2, 1, renk=YESIL); ax.text(2.25, 0.55, "C(2, 1)", color=YESIL, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
