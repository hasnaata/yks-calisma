import sys; sys.path.insert(0, "tools")
from cizim import *

r = np.radians
R = 3.0
P = {k: R * np.array([np.cos(r(t)), np.sin(r(t))]) for k, t in (("A", 180), ("B", 50), ("C", 0), ("D", -100))}
fig, ax = sekil(4.8, 4.8)
ax.axis("off"); ax.set_aspect("equal")
t = np.linspace(0, 2*np.pi, 400)
ax.plot(R*np.cos(t), R*np.sin(t), color=YAZI)
A, B, C, D = P["A"], P["B"], P["C"], P["D"]; O = np.array([0.0, 0.0])
for X, Y in ((A, B), (B, C), (C, D), (D, A), (A, C)):
    ax.plot([X[0], Y[0]], [X[1], Y[1]], color=YAZI, lw=1.8)
for X in (B, D):
    ax.plot([O[0], X[0]], [O[1], X[1]], color=MAVI, ls="--", lw=1.8)
aci(ax, A, B, C, r=1.0, ad="25°", renk=YESIL)
aci(ax, C, D, A, r=0.9, ad="40°", renk=YESIL)
aci(ax, O, D, B, r=0.5, ad="?", renk=KIRMIZI)
nokta(ax, *A, "A", dx=-0.45, dy=-0.1)
nokta(ax, *B, "B", dx=0.1, dy=0.15)
nokta(ax, *C, "C", dx=0.15, dy=-0.1)
nokta(ax, *D, "D", dx=-0.2, dy=-0.45)
nokta(ax, *O, "O", dx=-0.25, dy=0.2)
ax.set_xlim(-3.6, 3.6); ax.set_ylim(-3.6, 3.6)
kaydet(fig, __file__)
