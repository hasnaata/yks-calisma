# Alıştırma 11.2, soru 8: ABCD karesi, kenar 6. E, [BC]'nin orta noktası (|BE| = |EC| = 3); F ∈ [DC], |DF| = 2. m(EAF) = 45°.
import sys; sys.path.insert(0, "tools")
from cizim import *

P = lambda x, y: np.array([float(x), float(y)])
fig, ax = sekil(4.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
A, B, C, D = P(0, 0), P(6, 0), P(6, 6), P(0, 6)
E, F = P(6, 3), P(2, 6)
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, E), color=MAVI, lw=2); ax.plot(*zip(A, F), color=MAVI, lw=2)
aci(ax, A, E, F, r=1.3, renk=KIRMIZI)
ax.text(1.55, 1.75, "?", color=KIRMIZI, fontsize=15, ha="center", va="center", fontweight="bold")
for X, ad, dx, dy in ((A, "A", -0.35, -0.3), (B, "B", 0.35, -0.3), (C, "C", 0.35, 0.3), (D, "D", -0.35, 0.3), (E, "E", 0.4, 0), (F, "F", 0, 0.4)):
    nokta(ax, *X); ax.text(X[0] + dx, X[1] + dy, ad, ha="center", va="center", fontsize=14)
ax.text(6.35, 1.5, "3", fontsize=13, ha="center", va="center")
ax.text(6.35, 4.5, "3", fontsize=13, ha="center", va="center")
ax.text(1, 6.4, "2", fontsize=13, ha="center", va="center")
ax.text(4, 6.4, "4", fontsize=13, ha="center", va="center")
ax.text(3, -0.45, "6", fontsize=13, ha="center", va="center")
ax.set_xlim(-0.9, 6.9); ax.set_ylim(-0.9, 6.9)
print("EAF", np.degrees(np.arctan2(6, 2) - np.arctan2(3, 6)))
kaydet(fig, __file__)
