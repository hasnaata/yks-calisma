import sys; sys.path.insert(0, "tools")
from cizim import *

# d: 2x − y + 1 = 0 (y = 2x + 1). A(5, 1), dikme ayağı K(1, 3), simetrik A'(−3, 5).
fig, ax = sekil(5.6, 4.6)
eksenler(ax, x=(-4.6, 6.4), y=(-1.6, 6.6))
ax.set_aspect("equal"); ax.set_xticks(range(-4, 7)); ax.set_xticklabels([]); ax.set_yticks(range(-1, 7)); ax.set_yticklabels([])
kutu = dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9)
xs = np.array([-1.3, 2.7]); ax.plot(xs, 2 * xs + 1, color=MAVI)
ax.text(2.0, 6.1, "d: 2x − y + 1 = 0", color=MAVI, fontsize=12, bbox=kutu)
ax.plot([5, -3], [1, 5], "--", color=SOLUK, lw=1.5)
# dik açı işareti K'de
u = np.array([1, 2]) / np.sqrt(5); v = np.array([2, -1]) / np.sqrt(5); s = 0.35; K = np.array([1, 3])
q = [K + s * u, K + s * u + s * v, K + s * v]; ax.plot([p[0] for p in q], [p[1] for p in q], color=SOLUK, lw=1.2)
nokta(ax, 5, 1, renk=MAVI); ax.text(5.1, 1.25, "A(5, 1)", color=MAVI, fontsize=12, bbox=kutu)
nokta(ax, 1, 3, renk=KIRMIZI); ax.text(1.25, 3.35, "K(1, 3)", color=KIRMIZI, fontsize=12, bbox=kutu)
nokta(ax, -3, 5, renk=YESIL); ax.text(-3.2, 5.35, "A'(−3, 5)", color=YESIL, fontsize=12, bbox=kutu)
kaydet(fig, __file__)
