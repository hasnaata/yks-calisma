import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 34: O merkez; AOB = 80°, BDC = 35° -> yay BC = 70°, yay AB + BC = 150°, ADC = 75°.
O = np.array([0.0, 0.0]); r = 3.0
p = lambda deg: O + r * np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
A = p(150); B = p(70); C = p(0); D = p(222)
fig, ax = sekil(5.0, 5.0)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, r, fill=False, color=YAZI, lw=1.8))
ax.plot(*zip(A, O, B), color=MAVI, lw=1.8)
ax.plot(*zip(B, D, C), color=YESIL, lw=1.8)
ax.plot(*zip(A, D), color=SOLUK, lw=1.4, ls="--")
for P in (A, B, C, D): nokta(ax, *P)
nokta(ax, *O, renk=MAVI)
for P, ad in ((A, "A"), (B, "B"), (C, "C"), (D, "D")):
    u = (P - O) / r; ax.text(*(P + 0.4 * u), ad, ha="center", va="center")
ax.text(O[0] + 0.05, O[1] - 0.4, "O", ha="center", va="center", color=MAVI)
aci(ax, O, A, B, r=0.55, ad="80°", renk=MAVI)
aci(ax, D, B, C, r=1.0, ad="35°", renk=YESIL)
ax.set_xlim(-3.7, 3.7); ax.set_ylim(-3.7, 3.7)
kaydet(fig, __file__)
