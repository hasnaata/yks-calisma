import sys; sys.path.insert(0, "tools")
from cizim import *

# d, A noktasında teğet. AB yayı 80°, m(ACB) = 40°, x: teğetin sol kolu ile [AB] arasındaki açı (140°).
fig, ax = sekil(4.8, 4.2)
ax.axis("off"); ax.set_aspect("equal")
P = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.5)
A, B, C = P(270), P(350), P(150)
ax.plot([-1.7, 1.7], [-1, -1], color=YAZI, lw=1.8); ax.text(1.75, -1, "d", va="center", fontsize=13)
ax.plot(*zip(A, B), color=MAVI); ax.plot(*zip(C, A), color=YESIL); ax.plot(*zip(C, B), color=YESIL)
for p, ad, dx, dy in ((A, "A", 0, -0.2), (B, "B", 0.14, 0.02), (C, "C", -0.15, 0.06)):
    ax.plot(*p, "o", color=YAZI, markersize=6); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13, ha="center", va="center")
nokta(ax, 0, 0, "O", dx=0.06, dy=0.06)
aci(ax, C, A, B, r=0.32, ad="", renk=YESIL)
u = (A - C) / np.linalg.norm(A - C) + (B - C) / np.linalg.norm(B - C); u /= np.linalg.norm(u)
ax.text(*(C + 0.55 * u), "40°", color=YESIL, fontsize=12, va="center", ha="center")
aci(ax, A, B, (-1.7, -1), r=0.25, ad="", renk=KIRMIZI)
ax.text(-0.38, -0.82, "x", color=KIRMIZI, fontsize=14, ha="center", va="center")
ax.set_xlim(-1.75, 1.9); ax.set_ylim(-1.35, 1.15)
kaydet(fig, __file__)
