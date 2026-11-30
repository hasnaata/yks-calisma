import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 33: A dik, [AH] ⊥ [BC], |AB| = 15, cos B = 3/5. |BH| = 9, |AH| = 12, |HC| = 16.
B = np.array([0.0, 0.0]); H = np.array([9.0, 0.0]); C = np.array([25.0, 0.0]); A = np.array([9.0, 12.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AB", uz(A, B), "cosB", 9 / uz(A, B), "A", np.degrees(np.arccos(np.dot(B - A, C - A) / uz(A, B) / uz(A, C))))
def dik(K, P, Q, r=0.9):
    a_ = (P - K) / uz(P, K) * r; b_ = (Q - K) / uz(Q, K) * r
    ax.plot(*zip(K + a_, K + a_ + b_, K + b_), color=SOLUK, lw=1.3)
fig, ax = sekil(6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Polygon([A, H, C], closed=True, facecolor=YESIL_ACIK, edgecolor="none", zorder=0))
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8)
dik(H, A, C); dik(A, B, C)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *H, renk=KIRMIZI)
ax.text(A[0], A[1] + 0.6, "A", ha="center", va="bottom")
ax.text(-0.6, 0, "B", ha="right", va="center")
ax.text(25.6, 0, "C", ha="left", va="center")
ax.text(9, -0.7, "H", ha="center", va="top", color=KIRMIZI)
ax.text(3.6, 6.6, "15", ha="right", va="bottom")
aci(ax, B, C, A, r=2.4, ad="")
ax.text(14.2, 3.6, "?", ha="center", va="center", fontsize=16, color=YESIL)
ax.set_xlim(-2, 27.5); ax.set_ylim(-2, 13.8)
kaydet(fig, __file__)
