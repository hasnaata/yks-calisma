import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 32: |AB| = 6, |AC| = 9, |BC| = 7,5; D ∈ [AC], |AD| = 4, |DC| = 5; m(ABD) = m(ACB).
# ABD ~ ACB: |AB|² = |AD|·|AC| = 36, |BD| = 7,5 · 6/9 = 5. Cevap 6 + 5 = 11.
B = np.array([0.0, 0.0]); C = np.array([7.5, 0.0])
ax_ = (36 - 81 + 7.5**2) / 15; A = np.array([ax_, np.sqrt(36 - ax_**2)])
D = A + 4 / 9 * (C - A)
print("AB", np.linalg.norm(A - B).round(3), "AC", np.linalg.norm(A - C).round(3), "BD", np.linalg.norm(B - D).round(3))
fig, ax = sekil(5.2, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(B, D), color=MAVI)
nokta(ax, *A, "A", dx=-0.15, dy=0.2); nokta(ax, *B, "B", dx=-0.45, dy=-0.4); nokta(ax, *C, "C", dx=0.15, dy=-0.4); nokta(ax, *D, "D", dx=0.18, dy=0.1)
aci(ax, B, A, D, r=0.9, renk=KIRMIZI)
aci(ax, C, A, B, r=0.9, renk=KIRMIZI)
def kenar(P, Q, s, d=-0.35):
    M = (P + Q) / 2; n = np.array([Q[1] - P[1], P[0] - Q[0]]); n = n / np.linalg.norm(n)
    ax.text(*(M + d * n), s, ha="center", va="center", fontsize=13)
kenar(A, D, "4"); kenar(D, C, "5"); kenar(C, B, "7,5")
ax.set_xlim(-0.8, 8.3); ax.set_ylim(-0.8, 6.6)
kaydet(fig, __file__)
