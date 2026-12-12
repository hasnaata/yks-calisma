import sys; sys.path.insert(0, "tools")
from cizim import *

# [AB] ve [CD] kirişleri E'de kesişiyor. AC yayı 100°, BD yayı 60°, m(AEC) = 80°.
fig, ax = sekil(4.8, 4.6)
ax.axis("off"); ax.set_aspect("equal")
r = 2
P = lambda a: np.array([r * np.cos(np.radians(a)), r * np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(r * np.cos(t), r * np.sin(t), color=SOLUK, lw=1.6)
def yay(a1, a2, renk):
    y = np.radians(np.linspace(a1, a2, 100)); ax.plot(r * np.cos(y), r * np.sin(y), color=renk, lw=4, alpha=0.85)
yay(40, 140, MAVI); yay(240, 300, YESIL)
A, C, B, D = P(40), P(140), P(240), P(300)
# kesişim
M = np.array([B - A, -(D - C)]).T
s = np.linalg.solve(M, C - A)[0]
E = A + s * (B - A)
ax.plot(*zip(A, B), color=YAZI); ax.plot(*zip(C, D), color=YAZI)
for p, ad, a in ((A, "A", 40), (C, "C", 140), (B, "B", 240), (D, "D", 300)):
    ax.plot(*p, "o", color=YAZI, markersize=7)
    ax.text(*(P(a) * 1.13), ad, ha="center", va="center", fontsize=13)
nokta(ax, *E, "E", dx=0.22, dy=-0.12)
aci(ax, E, A, C, r=0.45, ad="80°", renk=KIRMIZI)
aci(ax, E, B, D, r=0.45, ad="80°", renk=KIRMIZI)
ax.text(*(P(90) * 1.14), "100°", ha="center", va="center", color=MAVI, fontsize=13)
ax.text(*(P(270) * 1.16), "60°", ha="center", va="center", color=YESIL, fontsize=13)
ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6)
kaydet(fig, __file__)
