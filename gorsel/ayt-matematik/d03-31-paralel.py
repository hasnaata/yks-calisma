import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 3, Soru 31: d1 // d2. A d1 üzerinde, B d2 üzerinde. A'da d1 (sağ) ile AB arası 70°, [AE bu açının açıortayı (35° + 35°).
# B'de d2 (sağ) ile BE arası 40°. E'deki x = 35 + 40 = 75°.
yon = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A = np.array([0.0, 4.0])
B = A + (4.0 / np.sin(np.radians(70))) * yon(-70)
# E: A + s*yon(-35) = B + u*yon(40)
M = np.column_stack([yon(-35), -yon(40)]); s, u = np.linalg.solve(M, B - A); E = A + s * yon(-35)
print("B", B.round(3), "E", E.round(3))
v1 = A - E; v2 = B - E
print("x =", np.degrees(np.arccos(v1 @ v2 / np.linalg.norm(v1) / np.linalg.norm(v2))).round(3))
fig, ax = sekil(5.4, 4.0)
ax.set_aspect("equal"); ax.axis("off")
for y, ad in ((4, "$d_1$"), (0, "$d_2$")):
    ax.annotate("", xy=(7.2, y), xytext=(-2.0, y), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.4))
    ax.text(7.35, y, ad, va="center", fontsize=13)
ax.plot(*zip(A, B), color=YAZI)
ax.plot(*zip(A, E), color=MAVI); ax.plot(*zip(B, E), color=MAVI)
nokta(ax, *A, "A", dx=-0.35, dy=0.15); nokta(ax, *B, "B", dx=-0.4, dy=-0.45); nokta(ax, *E, "E", dx=0.15, dy=0.05)
aci(ax, A, A + (1, 0), E, r=1.0, ad="", renk=YESIL)
aci(ax, A, E, B, r=1.0, ad="", renk=YESIL)
ax.text(*(A + 1.55 * yon(-17.5)), "α", color=YESIL, ha="center", va="center", fontsize=12)
ax.text(*(A + 1.55 * yon(-52.5)), "α", color=YESIL, ha="center", va="center", fontsize=12)
aci(ax, B, B + (1, 0), E, r=0.8, ad="40°")
aci(ax, E, A, B, r=0.55, ad="x", renk=KIRMIZI)
ax.set_xlim(-2.2, 7.8); ax.set_ylim(-0.8, 4.6)
kaydet(fig, __file__)
