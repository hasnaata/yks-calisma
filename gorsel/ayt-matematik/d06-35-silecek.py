import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 6, Soru 35: silecek; O'dan 20 cm sonra 40 cm lastik (iç yarıçap 20, dış 60), 120° döner.
O = np.array([0.0, 0.0]); r1, r2 = 20.0, 60.0
a1, a2 = 30.0, 150.0
fig, ax = sekil(6.0, 3.8)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Wedge(O, r2, a1, a2, width=r2 - r1, facecolor=MAVI_ACIK, edgecolor=MAVI, lw=1.8))
p = lambda r, deg: O + r * np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
for d in (a1, a2):
    ax.plot(*zip(O, p(r1, d)), color=SOLUK, lw=1.4, ls="--")
nokta(ax, *O)
ax.text(0, -4.5, "O", ha="center", va="top")
for d, ad in ((a1, ("A", "B")), (a2, ("D", "C"))):
    for r, harf in zip((r1, r2), ad):
        P = p(r, d); nokta(ax, *P, renk=MAVI)
        dis = d - 90 if d == a1 else d + 90
        u = np.array([np.cos(np.radians(dis)), np.sin(np.radians(dis))])
        ax.text(*(P + 5 * u), harf, ha="center", va="center", color=MAVI)
aci(ax, O, p(r1, a1), p(r1, a2), r=8, renk=YAZI)
ax.text(0, 12.5, "120°", ha="center", va="center", fontsize=12)
# uzunluk etiketleri sağ kol üzerinde
def kol(r_a, r_b, metin):
    M = p((r_a + r_b) / 2, a1); n = np.array([np.cos(np.radians(a1 - 90)), np.sin(np.radians(a1 - 90))])
    ax.text(*(M + 4.5 * n), metin, ha="center", va="center", fontsize=12)
kol(0, r1, "20"); kol(r1, r2, "40")
ax.set_xlim(-60, 60); ax.set_ylim(-8, 66)
kaydet(fig, __file__)
