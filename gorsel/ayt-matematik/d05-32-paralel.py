import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 32: |AD| = 6, |DB| = 4, |BC| = 15; DE // BC, EF // AB (ölçekli).
B = np.array([0.0, 0.0]); C = np.array([15.0, 0.0])
A = B + 10 * np.array([np.cos(np.radians(65)), np.sin(np.radians(65))])
D = A + 0.6 * (B - A); E = A + 0.6 * (C - A); F = np.array([9.0, 0.0])
fig, ax = sekil(6, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(D, E), color=MAVI); ax.plot(*zip(E, F), color=YESIL)
for P, ad, dx, dy in ((A, "A", -0.3, 0.4), (B, "B", -0.9, -0.6), (C, "C", 0.3, -0.6), (D, "D", -0.9, 0.0), (E, "E", 0.3, 0.1), (F, "F", -0.2, -1.0)):
    nokta(ax, *P); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=14)
m1 = (A + D) / 2; m2 = (D + B) / 2
ax.text(m1[0] - 0.9, m1[1], "6", fontsize=13); ax.text(m2[0] - 0.9, m2[1], "4", fontsize=13)
ax.set_xlim(-1.5, 16.2); ax.set_ylim(-1.6, A[1] + 1.2)
kaydet(fig, __file__)
