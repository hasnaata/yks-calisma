import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 35: B = 45, C = 30, |AB| = 6 -> R = 6, |AC| = 6√2.
R = 6.0; Bd, Cd = 45, 30; Ad = 180 - Bd - Cd
a = 2 * R * np.sin(np.radians(Ad)); c = 2 * R * np.sin(np.radians(Cd)); b = 2 * R * np.sin(np.radians(Bd))
B = np.array([0.0, 0.0]); C = np.array([a, 0.0])
A = B + c * np.array([np.cos(np.radians(Bd)), np.sin(np.radians(Bd))])
# çevrel merkez
ox = a / 2; oy = (A[0]**2 + A[1]**2 - a * A[0]) / (2 * A[1]) if False else None
M = np.array([[2 * (C - B)[0], 2 * (C - B)[1]], [2 * (A - B)[0], 2 * (A - B)[1]]])
O = np.linalg.solve(M, [C @ C - B @ B, A @ A - B @ B])
print("AB", np.linalg.norm(A - B), "AC", np.linalg.norm(A - C), "R", np.linalg.norm(O - A))
fig, ax = sekil(5, 5)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, R, fill=False, color=SOLUK, lw=1.6))
ax.plot(*zip(A, B, C, A), color=YAZI)
for P in (A, B, C): nokta(ax, *P)
nokta(ax, *O, renk=SOLUK)
ax.text(O[0] + 0.25, O[1] + 0.1, "O", color=SOLUK, ha="left", va="bottom")
ax.text(A[0], A[1] + 0.35, "A", ha="center", va="bottom")
ax.text(B[0] - 0.3, B[1] - 0.15, "B", ha="right", va="center")
ax.text(C[0] + 0.3, C[1] - 0.15, "C", ha="left", va="center")
aci(ax, B, C, A, r=1.2, ad="45°", renk=MAVI)
aci(ax, C, A, B, r=1.6, ad="30°", renk=YESIL)
Mab = (A + B) / 2; ax.text(Mab[0] - 0.45, Mab[1] + 0.3, "6", ha="right", va="center")
ax.set_xlim(O[0] - R - 0.6, O[0] + R + 0.6); ax.set_ylim(O[1] - R - 0.6, O[1] + R + 0.6)
kaydet(fig, __file__)
