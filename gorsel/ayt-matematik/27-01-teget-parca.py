import sys; sys.path.insert(0, "tools")
from cizim import *

# O merkezli çembere A'dan çizilen iki teğet; B ve C değme noktaları.
fig, ax = sekil(5.6, 3.6)
ax.axis("off"); ax.set_aspect("equal")
O = np.array([0.0, 0.0]); A = np.array([2.7, 0.0]); r = 1
f = np.arccos(r / A[0]); B = np.array([np.cos(f), np.sin(f)]); C = np.array([np.cos(f), -np.sin(f)])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.5)
ax.plot(*zip(A, B), color=MAVI, lw=2.2); ax.plot(*zip(A, C), color=MAVI, lw=2.2)
ax.plot(*zip(O, B), color=KIRMIZI, lw=1.6); ax.plot(*zip(O, C), color=KIRMIZI, lw=1.6)
ax.plot(*zip(O, A), color=YAZI, lw=1.3, ls="--")
for p in (B, C):
    u = (A - p) / np.linalg.norm(A - p) * 0.13; v = (O - p) / np.linalg.norm(O - p) * 0.13
    ax.plot([p[0] + u[0], p[0] + u[0] + v[0], p[0] + v[0]], [p[1] + u[1], p[1] + u[1] + v[1], p[1] + v[1]], color=SOLUK, lw=1.1)
for P, ad, dx, dy in ((A, "A", 0.2, 0), (B, "B", 0.02, 0.2), (C, "C", 0.02, -0.22), (O, "O", -0.2, 0)):
    ax.plot(*P, "o", color=YAZI, markersize=6); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=13, ha="center", va="center")
aci(ax, A, B, O, r=0.55, renk=YESIL); aci(ax, A, O, C, r=0.62, renk=YESIL)
aci(ax, O, B, A, r=0.25, renk=SARI); aci(ax, O, A, C, r=0.3, renk=SARI)
ax.text(*((A + B) / 2 + np.array([0.08, 0.2])), "x", color=MAVI, fontsize=14, ha="center")
ax.text(*((A + C) / 2 + np.array([0.08, -0.32])), "x", color=MAVI, fontsize=14, ha="center")
ax.text(*((O + B) / 2 + np.array([-0.18, 0.05])), "r", color=KIRMIZI, fontsize=14, ha="center")
ax.text(*((O + C) / 2 + np.array([-0.18, -0.15])), "r", color=KIRMIZI, fontsize=14, ha="center")
ax.set_xlim(-1.2, 3.1); ax.set_ylim(-1.2, 1.2)
kaydet(fig, __file__)
