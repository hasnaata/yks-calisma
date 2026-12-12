# Ders 11.2: ABC dik üçgeni, m(B) = 90°, |AB| = 4, D ∈ [BC], |BD| = 2, |DC| = 4. θ = m(DAC), tan θ = 4/7.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(5.2, 3.6)
ax.set_aspect("equal"); ax.axis("off")
A, B, D, C = P(0, 4), P(0, 0), P(2, 0), P(6, 0)
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=MAVI, lw=2)
ax.plot([0, 0.35, 0.35], [0.35, 0.35, 0], color=SOLUK, lw=1.2)          # dik açı işareti
aci(ax, A, B, D, r=0.95, renk=MAVI)
aci(ax, A, D, C, r=1.45, renk=KIRMIZI)
ax.text(0.22, 2.55, "β", color=MAVI, fontsize=13, ha="center", va="center")
ax.text(0.95, 2.6, "θ", color=KIRMIZI, fontsize=14, ha="center", va="center", fontweight="bold")
for X, ad, dx, dy in ((A, "A", -0.3, 0.2), (B, "B", -0.35, -0.3), (C, "C", 0.35, -0.3), (D, "D", 0, -0.45)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
ax.text(-0.35, 2, "4", fontsize=13, ha="center", va="center")
ax.text(1, -0.45, "2", fontsize=13, ha="center", va="center")
ax.text(4, -0.45, "4", fontsize=13, ha="center", va="center")
ax.set_xlim(-0.9, 6.8); ax.set_ylim(-0.9, 4.6)
print("tan BAC", 6 / 4, "tan BAD", 2 / 4, "theta", np.degrees(np.arctan(1.5) - np.arctan(0.5)))
kaydet(fig, __file__)
