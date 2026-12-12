import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 31: B = 50° (ABE = 30°, EBC = 20°), C = 55°, BAD = 40°, DAC = x (= 35°).
yon = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
B = np.array([0.0, 0.0]); C = np.array([7.0, 0.0])
t = np.linalg.solve(np.column_stack([yon(50), -yon(180 - 55)]), C - B); A = B + t[0] * yon(50)
# D: BC üzerinde, BAD = 40°  ->  A'dan çıkan doğrultu (A->B doğrultusu 40° döndürülür, saat yönünün tersine)
ab = np.degrees(np.arctan2(*(B - A)[::-1])); dAD = yon(ab + 40)
s = -A[1] / dAD[1]; D = A + s * dAD
# E: AC üzerinde, ABE = 30°  ->  B'den 50° − 30° = 20° doğrultusu
u = np.linalg.solve(np.column_stack([yon(20), -(C - A)]), A - B); E = B + u[0] * yon(20)
print("A", A.round(3), "D", D.round(3), "E", E.round(3))
fig, ax = sekil(5.6, 4.4)
ax.set_aspect("equal"); ax.axis("off")
ax.plot(*zip(A, B, C, A), color=YAZI)
ax.plot(*zip(A, D), color=YAZI); ax.plot(*zip(B, E), color=YAZI)
for P, ad, dx, dy in ((A, "A", -0.12, 0.22), (B, "B", -0.45, -0.3), (C, "C", 0.15, -0.3), (D, "D", -0.12, -0.5), (E, "E", 0.15, 0.08)):
    nokta(ax, *P); ax.text(P[0] + dx, P[1] + dy, ad, fontsize=14)
aci(ax, A, B, D, r=0.9, ad="40°")
aci(ax, A, D, C, r=1.25, ad="x", renk=KIRMIZI)
aci(ax, B, E, A, r=1.0, ad="30°")
aci(ax, B, C, E, r=1.5, ad="20°", renk=YESIL)
aci(ax, C, A, B, r=0.75, ad="55°")
ax.set_xlim(-0.8, 7.8); ax.set_ylim(-0.8, A[1] + 0.6)
kaydet(fig, __file__)
