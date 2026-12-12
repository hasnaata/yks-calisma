import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 33: A = 90°, B = 100°, C = 110° (dış açı 70°), D = 60° (x = 40). Ölçekli.
yon = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A = np.array([0.0, 0.0]); B = np.array([5.0, 0.0]); D = np.array([0.0, 6.0])
st = np.linalg.solve(np.column_stack([yon(80), -yon(-30)]), D - B); C = B + st[0] * yon(80)
print("C", C.round(3))
uz = C + 1.6 * yon(80)  # BC'nin C'den uzantısı
fig, ax = sekil(5.4, 4.6)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, D, A), color=YAZI)
ax.plot(*zip(C, uz), "--", color=SOLUK, lw=1.4)
for P, ad, dx, dy in ((A, "A", -0.45, -0.4), (B, "B", 0.15, -0.4), (C, "C", 0.25, -0.1), (D, "D", -0.45, 0.1)):
    nokta(ax, *P); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=14)
aci(ax, A, B, D, r=0.8, ad="2x + 10°")
aci(ax, B, C, A, r=0.6); ax.text(B[0] - 2.4, B[1] + 0.75, "3x − 20°", color=MAVI, fontsize=12)
aci(ax, D, A, C, r=0.7); ax.text(D[0] + 0.35, D[1] - 1.3, "x + 20°", color=MAVI, fontsize=12)
aci(ax, C, uz, D, r=0.6, ad="70°", renk=KIRMIZI)
ax.set_xlim(-1.3, max(C[0], uz[0]) + 1.8); ax.set_ylim(-0.9, max(D[1], uz[1]) + 0.6)
kaydet(fig, __file__)
