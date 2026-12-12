# Soru 7: ABC üçgeninde D ∈ [BC], |AB| = 8, m(B) = 30°, m(ADC) = 45°. |AD| = 4√2 (sorulan).
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(5.8, 3.2)
ax.set_aspect("equal"); ax.axis("off")
B = P(0, 0); A = 8 * P(np.cos(np.radians(30)), np.sin(np.radians(30))); D = P(A[0] - A[1], 0); C = P(10.5, 0)
print("AD", round(float(np.linalg.norm(A - D)), 4), "4√2 =", round(4 * 2 ** 0.5, 4))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=KIRMIZI, ls="--", lw=2)
for X, ad, dx, dy, renk in ((A, "A", 0, 0.42, YAZI), (B, "B", -0.38, -0.3, YAZI), (C, "C", 0.38, -0.3, YAZI), (D, "D", 0, -0.45, KIRMIZI)):
    nokta(ax, *X, renk=renk); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14, color=renk)
aci(ax, B, C, A, r=1.3); ax.text(1.85, 0.42, "30°", color=MAVI, fontsize=11.5, ha="center", va="center")
aci(ax, D, C, A, r=0.7); ax.text(D[0] + 1.25, 0.45, "45°", color=MAVI, fontsize=11.5, ha="center", va="center")
ax.text(3.2, 2.45, "8", fontsize=13, ha="center", va="center")
ax.text(4.55, 1.55, "?", color=KIRMIZI, fontsize=15, ha="center", va="center", fontweight="bold")
ax.set_xlim(-0.9, 11.4); ax.set_ylim(-0.9, 4.8)
kaydet(fig, __file__)
