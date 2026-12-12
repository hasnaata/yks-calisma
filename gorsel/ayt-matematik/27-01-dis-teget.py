import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC üçgeninin A köşesinin karşısındaki dış teğet çember: [BC]'ye T'de, [AB uzantısına K'de, [AC uzantısına L'de değer.
fig, ax = sekil(5.4, 4.6)
ax.axis("off"); ax.set_aspect("equal")
A, B, C = np.array([0.0, 0.0]), np.array([1.0, 2.0]), np.array([2.6, 0.3])
a, b, c = np.linalg.norm(B - C), np.linalg.norm(A - C), np.linalg.norm(A - B)
J = (-a * A + b * B + c * C) / (-a + b + c); u = (a + b + c) / 2
alan = abs((B - A)[0] * (C - A)[1] - (B - A)[1] * (C - A)[0]) / 2; ra = alan / (u - a)
ayak = lambda P, Q: P + np.dot(J - P, Q - P) / np.dot(Q - P, Q - P) * (Q - P)
K, L, T = ayak(A, B), ayak(A, C), ayak(B, C)
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(J[0] + ra * np.cos(t), J[1] + ra * np.sin(t), color=SOLUK, lw=1.5)
for P, Q in ((A, K), (A, L)):
    d = (Q - P) / np.linalg.norm(Q - P)
    ax.annotate("", xy=Q + 0.6 * d, xytext=P, arrowprops=dict(arrowstyle="->", color=YAZI, lw=1.6))
ax.plot(*zip(B, C), color=YAZI, lw=2)
ax.plot(*zip(A, K), color=KIRMIZI, lw=3.2, zorder=4); ax.plot(*zip(A, L), color=KIRMIZI, lw=3.2, zorder=4)
ax.plot(*zip(A, J), color=MAVI, lw=1.2, ls="--"); ax.plot(*zip(B, J), color=YESIL, lw=1.2, ls="--"); ax.plot(*zip(C, J), color=YESIL, lw=1.2, ls="--")
for P, ad, dx, dy in ((A, "A", -0.2, -0.15), (B, "B", -0.25, 0.05), (C, "C", 0.05, -0.28), (K, "K", -0.25, 0.08), (L, "L", 0.1, -0.28), (T, "T", 0.25, 0.12), (J, "O", 0.22, 0.12)):
    ax.plot(*P, "o", color=YAZI, markersize=5.5); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=13, ha="center", va="center")
ax.text(*((A + K) / 2 + np.array([-0.32, 0.1])), "u", color=KIRMIZI, fontsize=14, ha="center")
ax.text(*((A + L) / 2 + np.array([0.0, -0.28])), "u", color=KIRMIZI, fontsize=14, ha="center")
ax.set_xlim(-0.5, J[0] + ra + 0.3); ax.set_ylim(-0.5, J[1] + ra + 0.2)
print(a, b, c, u, ra, np.linalg.norm(K - A), np.linalg.norm(L - A))
kaydet(fig, __file__)
