import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC: A(1, −2), B(4, −2), C(1, 1). Öteleme: 5 birim sola, 3 birim yukarı.
# A'B'C': A'(−4, 1), B'(−1, 1), C'(−4, 4).
fig, ax = sekil(6, 4.8)
eksenler(ax, x=(-5.6, 5.4), y=(-3.0, 5.2))
ax.set_aspect("equal")
ax.set_xticks(range(-5, 6)); ax.set_xticklabels(["", "−4", "", "", "−1", "", "", "", "", "4", ""])
ax.set_yticks(range(-3, 6)); ax.set_yticklabels(["", "−2", "", "", "", "", "", "4", ""])
P = np.array([[1, -2], [4, -2], [1, 1]]); Q = P + np.array([-5, 3])
ax.add_patch(patches.Polygon(P, closed=True, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=2))
ax.add_patch(patches.Polygon(Q, closed=True, facecolor=YESIL_ACIK, edgecolor=YESIL, lw=2))
ok = dict(arrowstyle="-|>", lw=1.4, mutation_scale=13, color=SARI, ls="--")
for p, q in zip(P, Q):
    ax.annotate("", xy=q + 0.22 * (p - q) / np.linalg.norm(p - q), xytext=p, arrowprops=ok)
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
for (x, y), ad, dx, dy in zip(P, ("A", "B", "C"), (0.15, 0.15, 0.15), (-0.45, -0.45, 0.15)):
    ax.text(x + dx, y + dy, ad, color=MAVI, fontsize=13, bbox=kutu)
for (x, y), ad, dx, dy in zip(Q, ("A′", "B′", "C′"), (-0.55, 0.1, -0.6), (-0.45, 0.15, 0.1)):
    ax.text(x + dx, y + dy, ad, color=YESIL, fontsize=13, bbox=kutu)
kaydet(fig, __file__)
