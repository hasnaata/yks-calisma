import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 35: A dik, [AH] ⊥ [BC], |BH| = 4, tan C = 1/2. |AH| = 8, |HC| = 16, |AC| = 8√5.
B = np.array([0.0, 0.0]); H = np.array([4.0, 0.0]); C = np.array([20.0, 0.0]); A = np.array([4.0, 8.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AC", uz(A, C), "tanC", 8 / 16, "A açısı", np.degrees(np.arccos(np.dot(B - A, C - A) / uz(A, B) / uz(A, C))))
def dik(K, P, Q, r=0.7):
    a_ = (P - K) / uz(P, K) * r; b_ = (Q - K) / uz(Q, K) * r
    ax.plot(*zip(K + a_, K + a_ + b_, K + b_), color=SOLUK, lw=1.3)
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8)
dik(H, A, C); dik(A, B, C)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *H, renk=KIRMIZI)
ax.text(A[0], A[1] + 0.5, "A", ha="center", va="bottom")
ax.text(-0.5, 0, "B", ha="right", va="center")
ax.text(20.5, 0, "C", ha="left", va="center")
ax.text(4, -0.6, "H", ha="center", va="top", color=KIRMIZI)
ax.text(2, 0.35, "4", ha="center", va="bottom")
ax.text(12.4, 4.6, "?", ha="center", va="bottom", fontsize=15, color=KIRMIZI)
aci(ax, C, B, A, r=3.0)
ax.set_xlim(-1.5, 21.5); ax.set_ylim(-1.8, 9.6)
kaydet(fig, __file__)
