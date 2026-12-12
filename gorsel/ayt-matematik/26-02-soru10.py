import sys; sys.path.insert(0, "tools")
from cizim import *

# ABC çembere içten; m(B) = 40°, m(ACB) = 70°. A'daki teğet BC'nin uzantısını D'de kesiyor. x = m(ADC) = 30°.
fig, ax = sekil(5.6, 3.4)
ax.axis("off"); ax.set_aspect("equal")
P = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=SOLUK, lw=1.5)
A, C, B = P(90), P(10), P(230)
k = (1 - C[1]) / (C[1] - B[1]); D = C + k * (C - B)
ax.plot([-0.9, D[0]], [1, 1], color=YAZI, lw=1.7)
ax.plot(*zip(B, D), color=YAZI, lw=1.7); ax.plot(*zip(A, B), color=YAZI, lw=1.7); ax.plot(*zip(A, C), color=YAZI, lw=1.7)
for p, ad, dx, dy in ((A, "A", -0.02, 0.18), (B, "B", -0.12, -0.12), (C, "C", 0.02, -0.22), (D, "D", 0.15, 0.1)):
    ax.plot(*p, "o", color=YAZI, markersize=6); ax.text(p[0] + dx, p[1] + dy, ad, fontsize=13, ha="center", va="center")
aci(ax, B, A, C, r=0.3, ad="", renk=MAVI); ax.text(B[0] + 0.2, B[1] + 0.48, "40°", color=MAVI, fontsize=12, va="center")
aci(ax, C, B, A, r=0.2, ad="", renk=YESIL); ax.text(C[0] - 0.5, C[1] + 0.02, "70°", color=YESIL, fontsize=12, va="center")
aci(ax, D, (-0.9, 1), B, r=0.45, ad="", renk=KIRMIZI); ax.text(D[0] - 0.62, D[1] - 0.14, "x", color=KIRMIZI, fontsize=14, va="center")
ax.set_xlim(-1.2, D[0] + 0.35); ax.set_ylim(-1.15, 1.3)
kaydet(fig, __file__)
