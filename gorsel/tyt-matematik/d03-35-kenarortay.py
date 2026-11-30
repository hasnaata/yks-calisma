import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 35: [AH] yükseklik, [AD] kenarortay, G ağırlık merkezi. |AH| = 12, |HD| = 9 → |AD| = 15, |AG| = 10.
B = np.array([0.0, 0.0]); H = np.array([3.0, 0.0]); D = np.array([12.0, 0.0]); C = np.array([24.0, 0.0])
A = np.array([3.0, 12.0]); G = (A + B + C) / 3
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("AD", uz(A, D), "AG", uz(A, G), "G AD üzerinde", (D-A)[0]*(G-A)[1]-(D-A)[1]*(G-A)[0])
fig, ax = sekil(6, 3.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, H), color=KIRMIZI, lw=1.8)
ax.plot(*zip(A, D), color=MAVI, lw=1.8)
r = 0.8; ax.plot([H[0], H[0] + r, H[0] + r], [r, r, 0], color=SOLUK, lw=1.3)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *H, renk=KIRMIZI); nokta(ax, *D, renk=MAVI); nokta(ax, *G, renk=MAVI)
ax.text(A[0], A[1] + 0.5, "A", ha="center", va="bottom")
ax.text(-0.5, 0, "B", ha="right", va="center")
ax.text(24.5, 0, "C", ha="left", va="center")
ax.text(3, -0.6, "H", ha="center", va="top", color=KIRMIZI)
ax.text(12, -0.6, "D", ha="center", va="top", color=MAVI)
ax.text(G[0] + 0.6, G[1] + 0.2, "G", ha="left", va="bottom", color=MAVI)
ax.text(2.4, 6, "12", ha="right", va="center", color=KIRMIZI)
ax.text(7.5, -0.6, "9", ha="center", va="top")
ax.text(6.8, 8.6, "?", ha="center", va="center", fontsize=15, color=MAVI)
for M in ((B + D) / 2, (D + C) / 2):
    for dx in (-0.15, 0.15): ax.plot([M[0] + dx, M[0] + dx], [-0.35, 0.35], color=SOLUK, lw=1.4)
ax.set_xlim(-1.5, 25.5); ax.set_ylim(-1.8, 13.6)
kaydet(fig, __file__)
