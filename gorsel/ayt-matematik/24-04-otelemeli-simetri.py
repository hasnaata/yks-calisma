import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC: A(−3, 1), B(−1, 1), C(−3, 3). x eksenine göre simetri -> (−3, −1), (−1, −1), (−3, −3).
# Sonra 4 birim sağa -> A'(1, −1), B'(3, −1), C'(1, −3).
fig, ax = sekil(5.8, 4.8)
eksenler(ax, x=(-4.4, 4.6), y=(-3.9, 4.3))
ax.set_aspect("equal")
ax.set_xticks(range(-4, 5)); ax.set_xticklabels(["", "−3", "", "−1", "", "1", "", "3", ""])
ax.set_yticks(range(-3, 5)); ax.set_yticklabels(["−3", "", "−1", "", "1", "", "3", ""])
kutu = dict(facecolor="white", edgecolor="none", pad=1.0, alpha=0.9)
def ucgen(P, renk, dolgu, ls="-"):
    ax.add_patch(patches.Polygon(P, closed=True, facecolor=dolgu, edgecolor=renk, lw=2, ls=ls, zorder=3))
def donus(m, renk, ters):
    # ters=True: saat yönünün tersi
    t1, t2 = (200, 470) if ters else (-110, 160)
    ax.add_patch(patches.Arc(m, 0.6, 0.6, theta1=t1 if ters else t1, theta2=t2, color=renk, lw=1.5, zorder=5))
    son = np.radians(t2 if ters else t1)
    uc = (m[0] + 0.3 * np.cos(son), m[1] + 0.3 * np.sin(son))
    yon = np.array([-np.sin(son), np.cos(son)]) * (1 if ters else -1)
    ax.annotate("", xy=(uc[0] + 0.12 * yon[0], uc[1] + 0.12 * yon[1]), xytext=uc,
                arrowprops=dict(arrowstyle="-|>", color=renk, lw=1.5, mutation_scale=12), zorder=6)
ucgen([(-3, 1), (-1, 1), (-3, 3)], MAVI, MAVI_ACIK)
ucgen([(-3, -1), (-1, -1), (-3, -3)], SOLUK, "none", "--")
ucgen([(1, -1), (3, -1), (1, -3)], YESIL, YESIL_ACIK)
for (x, y, t, dx, dy, r) in [(-3, 1, "A", -0.5, -0.1, MAVI), (-1, 1, "B", 0.1, 0.05, MAVI), (-3, 3, "C", -0.5, 0.0, MAVI),
                             (1, -1, "A'", -0.15, 0.2, YESIL), (3, -1, "B'", 0.1, 0.1, YESIL), (1, -3, "C'", -0.62, -0.2, YESIL)]:
    ax.text(x + dx, y + dy, t, color=r, fontsize=12, fontweight="bold", zorder=6)
donus((-2.45, 1.6), MAVI, True)
donus((1.55, -1.6), YESIL, False)
ax.annotate("", xy=(0.55, -2.0), xytext=(-0.75, -2.0), arrowprops=dict(arrowstyle="-|>", color=SARI, lw=1.8))
ax.text(-0.95, -2.75, "4 birim sağa", color=SARI, fontsize=11, bbox=kutu)
ax.text(-4.3, 3.65, "ABC: saat yönünün tersi", color=MAVI, fontsize=11, bbox=kutu)
ax.text(1.0, 0.45, "A'B'C': saat yönü", color=YESIL, fontsize=11, bbox=kutu)
kaydet(fig, __file__)
