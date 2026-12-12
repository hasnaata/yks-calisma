import sys; sys.path.insert(0, "tools")
from cizim import *

# A dışarıda; A, B, C ve A, D, E doğrusal. BD yayı 40°, CE yayı 110°, m(CAE) = 35°.
fig, ax = sekil(5.4, 3.4)
ax.axis("off"); ax.set_aspect("equal")
P = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.5)
B, C, D, E = P(160), P(55), P(200), P(-55)
s = np.linalg.solve(np.array([B - C, -(D - E)]).T, E - C)[0]; A = C + s * (B - C)
ax.plot(*zip(A, C), color=YAZI, lw=1.7); ax.plot(*zip(A, E), color=YAZI, lw=1.7)
for p, ad, dx, dy in ((A, "A", -0.17, 0), (B, "B", -0.02, 0.2), (C, "C", 0.1, 0.16), (D, "D", -0.02, -0.21), (E, "E", 0.1, -0.16)):
    ax.plot(*p, "o", color=YAZI, markersize=6); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13, ha="center", va="center")
aci(ax, A, C, E, r=0.58, ad="", renk=YESIL)
ax.text(A[0] + 0.64, 0, "35°", color=YESIL, fontsize=12, va="center")
ax.text(-0.6, 0, "40°", color=KIRMIZI, fontsize=12, va="center", ha="center")
y = np.radians(np.linspace(160, 200, 50)); ax.plot(np.cos(y), np.sin(y), color=KIRMIZI, lw=3.5, alpha=0.85)
ax.text(1.1, 0, "?", color=MAVI, fontsize=15, va="center")
y = np.radians(np.linspace(-55, 55, 80)); ax.plot(np.cos(y), np.sin(y), color=MAVI, lw=3.5, alpha=0.85)
ax.set_xlim(A[0] - 0.35, 1.35); ax.set_ylim(-1.15, 1.15)
print(np.degrees(np.arccos(np.dot(C - A, E - A) / np.linalg.norm(C - A) / np.linalg.norm(E - A))))
kaydet(fig, __file__)
