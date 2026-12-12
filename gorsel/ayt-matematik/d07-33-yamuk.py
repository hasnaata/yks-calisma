import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 7, Soru 33: dik yamuk, A ve D'de dik açı, AB = 13, DC = 4, m(ACB) = 90 derece (h = 6).
A = np.array([0.0, 0.0]); B = np.array([13.0, 0.0]); C = np.array([4.0, 6.0]); D = np.array([0.0, 6.0])
print("CA.CB", float(np.dot(A - C, B - C)))
fig, ax = sekil(5.4, 3.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(A, C), color=MAVI, lw=1.8)
def kose(P, Q, R, s=0.5, renk=SOLUK):
    u = (Q - P)/np.linalg.norm(Q - P)*s; v = (R - P)/np.linalg.norm(R - P)*s
    ax.plot(*zip(P + u, P + u + v, P + v), color=renk, lw=1.2)
kose(A, B, D); kose(D, A, C); kose(C, A, B, s=0.6, renk=KIRMIZI)
for X in (A, B, C, D): nokta(ax, *X)
ax.text(-0.3, -0.1, "A", ha="right", va="top"); ax.text(13.3, -0.1, "B", ha="left", va="top")
ax.text(4.2, 6.25, "C", ha="left", va="bottom"); ax.text(-0.3, 6.25, "D", ha="right", va="bottom")
ax.text(6.5, -0.35, "13", ha="center", va="top"); ax.text(2, 6.3, "4", ha="center", va="bottom")
ax.set_xlim(-1, 14); ax.set_ylim(-1.3, 7.3)
kaydet(fig, __file__)
