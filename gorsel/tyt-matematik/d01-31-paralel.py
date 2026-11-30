import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 1, Soru 31: d1 // d2, kırık çizgi. A'da 40°, B'de x (= 70°), C'de 80°, D'de 50°.
yon = lambda t: np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
A = np.array([0.0, 6.0])
B = A + 4.0 * yon(-40)
C = B + 2.5 * yon(210)
L3 = C[1] / np.sin(np.radians(50)); D = C + L3 * yon(-50)
print("D", D.round(3))
fig, ax = sekil(5, 4.6)
ax.set_aspect("equal"); ax.axis("off")
for y, ad in ((6, "$d_1$"), (0, "$d_2$")):
    ax.annotate("", xy=(6.2, y), xytext=(-2.2, y), arrowprops=dict(arrowstyle="<->", color=SOLUK, lw=1.4))
    ax.text(6.35, y, ad, va="center", fontsize=13)
ax.plot(*zip(A, B, C, D), color=YAZI)
for P in (A, B, C, D): nokta(ax, *P)
aci(ax, A, A + (1, 0), B, r=0.7, ad="40°")
aci(ax, B, A, C, r=0.55, ad="x", renk=KIRMIZI)
aci(ax, C, B, D, r=0.5, ad="80°")
aci(ax, D, C, D + (-1, 0), r=0.6, ad="50°")
ax.set_xlim(-2.4, 6.9); ax.set_ylim(-0.5, 6.5)
kaydet(fig, __file__)
