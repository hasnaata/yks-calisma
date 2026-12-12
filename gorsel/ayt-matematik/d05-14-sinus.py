import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 14: |AB| = 6, A = 105°, B = 30°, C = 45° (ölçekli).
yon = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A = np.array([0.0, 0.0]); B = np.array([6.0, 0.0])
# C: A'dan 105°, B'den 150° doğrultusunda
t = np.linalg.solve(np.column_stack([yon(105), -yon(150)]), B - A)
C = A + t[0] * yon(105)
print("C", C.round(3), "AC", t[0].round(3))
fig, ax = sekil(5.6, 3.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
for P, ad, dx, dy in ((A, "A", -0.2, -0.5), (B, "B", 0.15, -0.35), (C, "C", -0.45, 0.1)):
    nokta(ax, *P); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=14)
aci(ax, A, B, C, r=0.6, ad="105°")
aci(ax, B, C, A, r=1.1, ad="30°")
ax.text(3, -0.5, "6", ha="center", fontsize=13)
ax.set_xlim(C[0] - 0.8, 6.8); ax.set_ylim(-0.8, C[1] + 0.6)
kaydet(fig, __file__)
