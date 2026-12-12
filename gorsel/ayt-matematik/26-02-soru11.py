import sys; sys.path.insert(0, "tools")
from cizim import *

# P, A, B ve P, C, D doğrusal; [AD] ile [BC] E'de kesişiyor. AC yayı 50°, BD yayı 110°.
# m(APC) = 30°, m(AEC) = 80°.
fig, ax = sekil(5.6, 3.4)
ax.axis("off"); ax.set_aspect("equal")
Pn = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.5)
A, B, C, D = Pn(155), Pn(55), Pn(205), Pn(-55)
def kesis(p1, p2, q1, q2):
    s = np.linalg.solve(np.array([p2 - p1, -(q2 - q1)]).T, q1 - p1)[0]; return p1 + s * (p2 - p1)
P = kesis(A, B, C, D); E = kesis(A, D, B, C)
ax.plot(*zip(P, B), color=YAZI, lw=1.7); ax.plot(*zip(P, D), color=YAZI, lw=1.7)
ax.plot(*zip(A, D), color=MAVI, lw=1.5); ax.plot(*zip(B, C), color=MAVI, lw=1.5)
for p, ad, dx, dy in ((P, "P", -0.17, 0), (A, "A", -0.06, 0.2), (B, "B", 0.1, 0.16), (C, "C", -0.06, -0.21), (D, "D", 0.1, -0.16), (E, "E", 0.18, 0)):
    ax.plot(*p, "o", color=YAZI, markersize=6); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13, ha="center", va="center")
aci(ax, P, B, D, r=0.7, ad="", renk=YESIL); ax.text(P[0] + 0.76, 0, "30°", color=YESIL, fontsize=12, va="center")
aci(ax, E, A, C, r=0.2, ad="", renk=KIRMIZI); ax.text(E[0] - 0.42, 0, "80°", color=KIRMIZI, fontsize=12, va="center", ha="center")
ang = lambda k, u, v: np.degrees(np.arccos(np.dot(u - k, v - k) / np.linalg.norm(u - k) / np.linalg.norm(v - k)))
print(ang(P, B, D), ang(E, A, C))
ax.set_xlim(P[0] - 0.35, 1.3); ax.set_ylim(-1.15, 1.15)
kaydet(fig, __file__)
