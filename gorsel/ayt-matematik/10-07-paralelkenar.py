# Paralelkenar ABCD: |AB| = 10, |AD| = 6, m(A) = 60°, m(B) = 120°. Köşegenler: |BD| = 2√19, |AC| = 14.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(6, 3.0)
ax.set_aspect("equal"); ax.axis("off")
A, B = P(0, 0), P(10, 0); D = 6 * P(np.cos(np.radians(60)), np.sin(np.radians(60))); C = B + D
print("BD", round(float(np.linalg.norm(B - D)), 4), "2√19 =", round(2 * 19 ** 0.5, 4), "AC", round(float(np.linalg.norm(A - C)), 4))
ax.add_patch(patches.Polygon([A, B, C, D], closed=True, facecolor=MAVI_ACIK, edgecolor="none"))
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(B, D), color=KIRMIZI, ls="--", lw=2)
ax.plot(*zip(A, C), color=MAVI, ls="--", lw=2)
for X, ad, dx, dy in ((A, "A", -0.4, -0.35), (B, "B", 0.4, -0.35), (C, "C", 0.4, 0.3), (D, "D", -0.4, 0.3)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
aci(ax, A, B, D, r=0.9); ax.text(1.95, 0.27, "60°", color=MAVI, fontsize=11, ha="center", va="center")
aci(ax, B, C, A, r=0.7, renk=KIRMIZI); ax.text(9.8, 1.45, "120°", color=KIRMIZI, fontsize=12, ha="center", va="center")
ax.text(5, -0.5, "10", ha="center", va="center", fontsize=13)
ax.text(0.85, 2.85, "6", ha="center", va="center", fontsize=13)
ax.text(5.5, 4.25, "2√19", color=KIRMIZI, fontsize=13, ha="center", va="center", fontweight="bold")
ax.text(9.7, 4.15, "14", color=MAVI, fontsize=13, ha="center", va="center", fontweight="bold")
ax.set_xlim(-1, 14); ax.set_ylim(-0.9, 5.9)
kaydet(fig, __file__)
