import sys; sys.path.insert(0, "tools")
from cizim import *

# A'dan çizilen iki teğet: B, C değme noktaları. Küçük BC yayı 110°, m(BAC) = 70°, m(BOC) = 110°.
fig, ax = sekil(5.6, 3.8)
ax.axis("off"); ax.set_aspect("equal")
P = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.5)
y = np.radians(np.linspace(125, 235, 100)); ax.plot(np.cos(y), np.sin(y), color=KIRMIZI, lw=4, alpha=0.85)
B, C = P(125), P(235)
A = np.array([-1 / np.cos(np.radians(55)), 0])
O = np.array([0.0, 0.0])
ax.plot(*zip(A, B), color=YAZI, lw=1.8); ax.plot(*zip(A, C), color=YAZI, lw=1.8)
ax.plot(*zip(O, B), color=MAVI, lw=1.5, ls="--"); ax.plot(*zip(O, C), color=MAVI, lw=1.5, ls="--")
for p, q in ((B, A), (C, A)):
    u = (q - p) / np.linalg.norm(q - p) * 0.12; v = (O - p) / np.linalg.norm(O - p) * 0.12
    ax.plot([p[0] + u[0], p[0] + u[0] + v[0], p[0] + v[0]], [p[1] + u[1], p[1] + u[1] + v[1], p[1] + v[1]], color=SOLUK, lw=1.1)
for p, ad, dx, dy in ((A, "A", -0.2, 0), (B, "B", -0.05, 0.2), (C, "C", -0.05, -0.22), (O, "O", 0.17, 0)):
    ax.plot(*p, "o", color=YAZI, markersize=6); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13, ha="center", va="center")
aci(ax, A, B, C, r=0.3, ad="", renk=YESIL)
ax.text(A[0] + 0.35, 0, "70°", color=YESIL, fontsize=12, va="center")
aci(ax, O, B, C, r=0.22, ad="", renk=MAVI)
ax.text(-0.52, 0.0, "110°", color=MAVI, fontsize=12, va="center", ha="center")
ax.text(-0.84, 0.42, "110°", color=KIRMIZI, fontsize=12, va="center", ha="left")
ax.set_xlim(-2.0, 1.15); ax.set_ylim(-1.15, 1.15)
kaydet(fig, __file__)
