import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 4, Soru 33: ikizkenar yamuk, |AB| = 22, yükseklik 8, [AC] A açısının açıortayı (|AD| = |DC| = |BC| = 10).
A = np.array([0.0, 0.0]); B = np.array([22.0, 0.0]); D = np.array([6.0, 8.0]); C = np.array([16.0, 8.0]); H = np.array([6.0, 0.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AD", uz(A, D), "BC", uz(B, C), "DC", uz(D, C))
fig, ax = sekil(6, 2.8)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, C), color=MAVI, lw=1.8)
ax.plot(*zip(D, H), color=KIRMIZI, lw=1.6, ls="--")
s = 0.6
ax.plot(*zip(H + (s, 0), H + (s, s), H + (0, s)), color=SOLUK, lw=1.3)
aci(ax, A, B, C, r=2.6, renk=MAVI); aci(ax, A, C, D, r=3.0, renk=MAVI)
for P in (A, B, C, D): nokta(ax, *P)
ax.text(-0.4, 0, "A", ha="right", va="center"); ax.text(22.4, 0, "B", ha="left", va="center")
ax.text(C[0] + 0.3, C[1] + 0.3, "C", ha="left", va="bottom"); ax.text(D[0] - 0.3, D[1] + 0.3, "D", ha="right", va="bottom")
ax.text(H[0], -0.4, "H", ha="center", va="top", color=KIRMIZI)
ax.text(14.0, -0.4, "22", ha="center", va="top")
ax.text(6.4, 4.6, "8", ha="left", va="center", color=KIRMIZI)
ax.set_xlim(-1.5, 23.5); ax.set_ylim(-2.0, 9.6)
kaydet(fig, __file__)
