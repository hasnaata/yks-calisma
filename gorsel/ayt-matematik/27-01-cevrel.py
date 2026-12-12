import sys; sys.path.insert(0, "tools")
from cizim import *

# Dar açılı ABC üçgeni, çevrel çemberi ve kenar orta dikmeleri. O: çevrel çemberin merkezi.
fig, ax = sekil(4.8, 4.6)
ax.axis("off"); ax.set_aspect("equal")
A, B, C = np.array([1.6, 3.6]), np.array([0.0, 0.0]), np.array([5.0, 0.0])
def merkez(A, B, C):
    d = 2 * (A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]))
    ux = ((A @ A) * (B[1] - C[1]) + (B @ B) * (C[1] - A[1]) + (C @ C) * (A[1] - B[1])) / d
    uy = ((A @ A) * (C[0] - B[0]) + (B @ B) * (A[0] - C[0]) + (C @ C) * (B[0] - A[0])) / d
    return np.array([ux, uy])
O = merkez(A, B, C); R = np.linalg.norm(A - O)
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(O[0] + R * np.cos(t), O[1] + R * np.sin(t), color=SOLUK, lw=1.5)
ax.plot(*zip(A, B, C, A), color=YAZI, lw=2)
for P, Q in ((A, B), (B, C), (C, A)):
    M = (P + Q) / 2; u = (Q - P) / np.linalg.norm(Q - P); n = np.array([-u[1], u[0]])
    if np.dot(O - M, n) < 0: n = -n
    ax.plot([M[0], O[0]], [M[1], O[1]], color=MAVI, lw=1.4, ls="--")
    s = 0.2
    ax.plot([M[0] + s * u[0], M[0] + s * u[0] + s * n[0], M[0] + s * n[0]], [M[1] + s * u[1], M[1] + s * u[1] + s * n[1], M[1] + s * n[1]], color=MAVI, lw=1.1)
for P in (A, B, C):
    ax.plot(*zip(O, P), color=KIRMIZI, lw=1.8)
for P, ad, dx, dy in ((A, "A", 0, 0.28), (B, "B", -0.3, -0.15), (C, "C", 0.3, -0.15), (O, "O", 0.33, 0.28)):
    ax.plot(*P, "o", color=YAZI, markersize=6); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=13, ha="center", va="center")
ax.text(*((O + C) / 2 + np.array([0.15, 0.2])), "R", color=KIRMIZI, fontsize=13, ha="center")
ax.text(*((O + A) / 2 + np.array([0.25, 0.0])), "R", color=KIRMIZI, fontsize=13, ha="center")
ax.text(*((O + B) / 2 + np.array([0.0, 0.25])), "R", color=KIRMIZI, fontsize=13, ha="center")
ax.set_xlim(O[0] - R - 0.4, O[0] + R + 0.4); ax.set_ylim(O[1] - R - 0.3, O[1] + R + 0.3)
kaydet(fig, __file__)
