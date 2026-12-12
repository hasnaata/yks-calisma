import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 10, Soru 31: A'da dik açı, |AB| = 6, |AC| = 8. [BC]'nin kenar orta dikmesi [AC]'yi D'de keser; |AD| = 7/4.
A = np.array([0.0, 0.0]); C = np.array([8.0, 0.0]); B = np.array([0.0, 6.0])
M = (B + C) / 2; D = np.array([7 / 4, 0.0])
uz = lambda P, Q: float(np.linalg.norm(P - Q))
print("DB", uz(D, B), "DC", uz(D, C), "MD.BC", np.dot(D - M, C - B))
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(M, D), color=KIRMIZI, lw=1.8, ls="--")
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *D, renk=KIRMIZI); nokta(ax, *M, renk=KIRMIZI)
# dik açı işaretleri
s = 0.4
ax.plot([s, s, 0], [0, s, s], color=YAZI, lw=1.2)
u = (C - B) / uz(B, C); n = (D - M) / uz(D, M)
q = 0.35; ax.plot(*zip(M + q * u, M + q * u + q * n, M + q * n), color=KIRMIZI, lw=1.2)
# eşlik çentikleri BM = MC
for P, Q in ((B, M), (M, C)):
    o = (P + Q) / 2; nn = np.array([-u[1], u[0]]) * 0.18
    ax.plot(*zip(o - nn, o + nn), color=YAZI, lw=1.6)
ax.text(-0.3, -0.3, "A", ha="right", va="top")
ax.text(-0.3, 6.1, "B", ha="right", va="center")
ax.text(8.3, -0.2, "C", ha="left", va="center")
ax.text(D[0], -0.35, "D", ha="center", va="top", color=KIRMIZI)
ax.text(M[0] + 0.25, M[1] + 0.25, "M", ha="left", va="bottom", color=KIRMIZI)
ax.text(-0.35, 3, "6", ha="right", va="center")
ax.annotate("", xy=(8, -1.15), xytext=(0, -1.15), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.2))
ax.plot([0, 0], [-0.9, -1.4], color=SOLUK, lw=1); ax.plot([8, 8], [-0.9, -1.4], color=SOLUK, lw=1)
ax.text(4.0, -1.3, "8", ha="center", va="top")
ax.text(0.85, -0.35, "x", ha="center", va="top", color=MAVI, fontsize=14)
ax.set_xlim(-1.0, 9.0); ax.set_ylim(-2.0, 6.8)
kaydet(fig, __file__)
