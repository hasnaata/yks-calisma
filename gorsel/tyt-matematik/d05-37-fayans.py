import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 5, Soru 37: 5 eş dikdörtgen fayans. Üstte 3 dik, altta 2 yatık fayans. Gerçek fayans 30 cm x 20 cm; tezgâh 60 x 50.
a, b = 30, 20
fig, ax = sekil(4.4, 3.8)
ax.set_aspect("equal"); ax.axis("off")
parca = [(0, 0, a, b), (a, 0, a, b), (0, b, b, a), (b, b, b, a), (2 * b, b, b, a)]
for x, y, w, h in parca:
    ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=SARI_ACIK, edgecolor=SARI, lw=1.6))
ax.add_patch(patches.Rectangle((0, 0), 2 * a, a + b, facecolor="none", edgecolor=YAZI, lw=2.4))
for P, s, ha, va in (((0, a + b), "A", "right", "bottom"), ((2 * a, a + b), "B", "left", "bottom"), ((2 * a, 0), "C", "left", "top"), ((0, 0), "D", "right", "top")):
    ax.text(P[0] + (-1.2 if ha == "right" else 1.2), P[1] + (1.2 if va == "bottom" else -1.2), s, ha=ha, va=va)
ax.set_xlim(-5, 2 * a + 5); ax.set_ylim(-5, a + b + 5)
print("tezgah", 2 * a, a + b, "cevre", 2 * (2 * a + a + b))
kaydet(fig, __file__)
