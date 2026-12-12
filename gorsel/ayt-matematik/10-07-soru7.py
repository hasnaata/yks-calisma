# Soru 7: ABC üçgeninde |AB| = 8, m(B) = 60°, D ∈ [BC], |BD| = 3, |DC| = 7. |AD| = 7 (sorulan).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
B, C = P(0, 0), P(10, 0); A = 8 * P(np.cos(np.radians(60)), np.sin(np.radians(60))); D = P(3, 0)
print("AD", round(float(np.linalg.norm(A - D)), 4), "AC", round(float(np.linalg.norm(A - C)), 4))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=KIRMIZI, ls="--", lw=2)
for X, ad, dx, dy, renk in ((A, "A", 0, 0.42, YAZI), (B, "B", -0.38, -0.3, YAZI), (C, "C", 0.38, -0.3, YAZI), (D, "D", 0, -0.45, KIRMIZI)):
    nokta(ax, *X, renk=renk); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14, color=renk)
aci(ax, B, C, A, r=0.8); ax.text(1.3, 0.48, "60°", color=MAVI, fontsize=11.5, ha="center", va="center")
ax.text(1.4, 3.75, "8", fontsize=13, ha="center", va="center")
ax.text(1.5, -0.45, "3", fontsize=13, ha="center", va="center")
ax.text(6.5, -0.45, "7", fontsize=13, ha="center", va="center")
ax.text(3.95, 2.3, "?", color=KIRMIZI, fontsize=15, ha="center", va="center", fontweight="bold")
ax.set_xlim(-0.9, 10.9); ax.set_ylim(-0.9, 7.6)
kaydet(fig, __file__)
