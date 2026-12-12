import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC üçgeninin iç teğet çemberi; D, E, F değme noktaları. Teğet parçaları x, y, z.
fig, ax = sekil(5.2, 4.4)
ax.axis("off"); ax.set_aspect("equal")
A, B, C = np.array([1.7, 4.2]), np.array([0.0, 0.0]), np.array([6.0, 0.0])
a, b, c = np.linalg.norm(B - C), np.linalg.norm(A - C), np.linalg.norm(A - B)
I = (a * A + b * B + c * C) / (a + b + c); u = (a + b + c) / 2
alan = abs((B - A)[0] * (C - A)[1] - (B - A)[1] * (C - A)[0]) / 2; r = alan / u
ayak = lambda P, Q: P + np.dot(I - P, Q - P) / np.dot(Q - P, Q - P) * (Q - P)
D, E, F = ayak(A, B), ayak(A, C), ayak(B, C)
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(I[0] + r * np.cos(t), I[1] + r * np.sin(t), color=SOLUK, lw=1.5)
for P, Q, renk in ((A, D, KIRMIZI), (A, E, KIRMIZI), (B, D, YESIL), (B, F, YESIL), (C, F, MAVI), (C, E, MAVI)):
    ax.plot(*zip(P, Q), color=renk, lw=3)
for P in (A, B, C): ax.plot(*zip(P, I), color=SOLUK, lw=1.1, ls="--")
for Q in (D, E, F): ax.plot(*zip(I, Q), color=YAZI, lw=1.2)
for P, ad, dx, dy in ((A, "A", 0, 0.28), (B, "B", -0.28, -0.12), (C, "C", 0.28, -0.12), (D, "D", -0.3, 0.05), (E, "E", 0.3, 0.08), (F, "F", 0, -0.3), (I, "I", 0.05, 0.28)):
    ax.plot(*P, "o", color=YAZI, markersize=5.5); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=13, ha="center", va="center")
def etiket(P, Q, metin, renk, k):
    M = (P + Q) / 2; d = (Q - P) / np.linalg.norm(Q - P); n = np.array([-d[1], d[0]])
    if np.dot(M - I, n) < 0: n = -n
    ax.text(*(M + k * n), metin, color=renk, fontsize=14, ha="center", va="center")
etiket(A, D, "x", KIRMIZI, 0.3); etiket(A, E, "x", KIRMIZI, 0.3)
etiket(B, D, "y", YESIL, 0.3); etiket(B, F, "y", YESIL, 0.3)
etiket(C, F, "z", MAVI, 0.3); etiket(C, E, "z", MAVI, 0.3)
ax.text(*((I + F) / 2 + np.array([0.15, 0])), "r", fontsize=13, va="center")
ax.set_xlim(-0.6, 6.6); ax.set_ylim(-0.6, 4.7)
print(a, b, c, u, r)
kaydet(fig, __file__)
