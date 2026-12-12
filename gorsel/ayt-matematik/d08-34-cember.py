import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 8, Soru 34: yaylar AB = 110, BC = 50, CD = 100, DA = 100. d, A'da teğet.
# d ile [AD] arası 50 (= DA/2), m(AED) = 75 (= (DA + BC)/2), istenen m(BAC) = 25.
P = lambda deg: np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))]) * 3
A, B, C, D = P(270), P(20), P(70), P(170)
def kes(P1, P2, Q1, Q2):
    M = np.array([P2 - P1, -(Q2 - Q1)]).T; t, s = np.linalg.solve(M, Q1 - P1); return P1 + t * (P2 - P1)
E = kes(A, C, B, D)
v = lambda U, W: np.degrees(np.arccos(np.dot(U, W) / np.linalg.norm(U) / np.linalg.norm(W)))
print("AED", v(A - E, D - E), "BAC", v(B - A, C - A), "teget-AD", v(np.array([-1, 0]), D - A))
fig, ax = sekil(5.2, 5.0)
ax.set_aspect("equal"); ax.axis("off")
tt = np.linspace(0, 2 * np.pi, 300); ax.plot(3 * np.cos(tt), 3 * np.sin(tt), color=YAZI)
ax.plot([-4.6, 4.6], [-3, -3], color=SOLUK, lw=1.8); ax.text(4.6, -2.75, "d", color=SOLUK, ha="right")
ax.plot(*zip(A, C), color=MAVI, lw=1.8); ax.plot(*zip(B, D), color=YESIL, lw=1.8)
ax.plot(*zip(A, D), color=YAZI, lw=1.6); ax.plot(*zip(A, B), color=YAZI, lw=1.6)
for Q in (A, B, C, D): nokta(ax, *Q)
nokta(ax, *E, renk=KIRMIZI)
ax.text(A[0], A[1] - 0.35, "A", ha="center", va="top")
ax.text(B[0] + 0.3, B[1], "B", ha="left", va="center")
ax.text(C[0] + 0.15, C[1] + 0.3, "C", ha="left", va="bottom")
ax.text(D[0] - 0.3, D[1], "D", ha="right", va="center")
ax.text(E[0] - 0.2, E[1] + 0.3, "E", ha="right", va="bottom", color=KIRMIZI)
aci(ax, A, np.array([-4.0, -3.0]), D, r=0.9, ad="50°", renk=SARI)
aci(ax, E, A, D, r=0.55, ad="75°", renk=KIRMIZI)
aci(ax, A, B, C, r=1.1, ad="?", renk=MAVI)
ax.set_xlim(-4.8, 4.8); ax.set_ylim(-4.0, 3.6)
kaydet(fig, __file__)
