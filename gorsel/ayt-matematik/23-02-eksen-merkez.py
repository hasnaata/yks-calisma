import sys; sys.path.insert(0, "tools")
from cizim import *

# Üç özel durum: merkez orijinde, x ekseninde, y ekseninde
fig, ax = sekil(5.6, 5.0)
eksenler(ax, x=(-3.2, 7.6), y=(-3.0, 7.6))
ax.set_aspect("equal")
ax.set_xticks([-2, 2, 5]); ax.set_xticklabels(["", "", ""])
ax.set_yticks([-2, 2, 5]); ax.set_yticklabels(["", "", ""])
t = np.linspace(0, 2 * np.pi, 400)
kutu = dict(facecolor="white", edgecolor="none", pad=1.5, alpha=0.9)
# merkez orijinde, r = 2
ax.plot(2 * np.cos(t), 2 * np.sin(t), color=MAVI)
nokta(ax, 0, 0, "O", dx=0.2, dy=0.25, renk=MAVI)
ax.text(-2.9, -2.75, "x² + y² = 4", color=MAVI, fontsize=12.5, bbox=kutu)
# merkez x ekseninde (5, 0), r = 1,5
ax.plot(5 + 1.5 * np.cos(t), 1.5 * np.sin(t), color=YESIL)
nokta(ax, 5, 0, "M(5, 0)", dx=-0.75, dy=0.3, renk=YESIL)
ax.text(3.2, -2.6, "(x − 5)² + y² = 2,25", color=YESIL, fontsize=12, bbox=kutu)
# merkez y ekseninde (0, 5), r = 1,5
ax.plot(1.5 * np.cos(t), 5 + 1.5 * np.sin(t), color=KIRMIZI)
nokta(ax, 0, 5, "M(0, 5)", dx=0.2, dy=0.25, renk=KIRMIZI)
ax.text(1.7, 6.3, "x² + (y − 5)² = 2,25", color=KIRMIZI, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
