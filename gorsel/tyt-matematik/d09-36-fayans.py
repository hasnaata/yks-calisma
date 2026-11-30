import sys; sys.path.insert(0, "tools")
from cizim import *

# Deneme 9, Soru 36: bir köşede iki eş düzgün çokgen + bir kare: 2x + 90 = 360, x = 135, n = 8, köşegen 20.
# Fayanslar tam çizilir, yalnızca köşe çevresindeki daire içi gösterilir (kenar sayısı sayılamasın).
def duzgun(k, yon, n, a=1.0):
    """k köşesinden başlayıp yon açısıyla giden ilk kenarla, saat yönünün tersine düzgün n-gen."""
    P = [np.array(k, float)]; t = yon
    for _ in range(n - 1):
        P.append(P[-1] + a * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])); t += 360 / n
    return np.array(P)
O = (0.0, 0.0)
oct1 = duzgun(O, 0, 8)          # iç açısı O'da 0..135 arası
kare = duzgun(O, 135, 4)        # 135..225
oct2 = duzgun(O, 225, 8)        # 225..360
fig, ax = sekil(4.2, 4.2)
ax.set_aspect("equal"); ax.axis("off")
ax.add_patch(patches.Circle(O, 1.55, facecolor="#efece4", edgecolor="none"))
daire = patches.Circle(O, 1.55, transform=ax.transData)
for P, r in ((oct1, SARI_ACIK), (kare, MAVI_ACIK), (oct2, SARI_ACIK)):
    p = patches.Polygon(P, closed=True, facecolor=r, edgecolor=YAZI, lw=2.0); ax.add_patch(p); p.set_clip_path(daire)
ax.add_patch(patches.Circle(O, 1.55, facecolor="none", edgecolor=SOLUK, lw=1.2, ls="--"))
nokta(ax, *O)
k1, k2 = np.array([np.cos(np.radians(135)), np.sin(np.radians(135))]) * 0.28, np.array([np.cos(np.radians(225)), np.sin(np.radians(225))]) * 0.28
ax.plot(*zip(k1, k1 + k2, k2), color=YAZI, lw=1.3)
ax.text(-0.75, 0.0, "kare", ha="center", va="center", color=MAVI, fontsize=12)
ax.text(0.55, 0.62, "?", ha="center", va="center", color=SARI, fontsize=16)
ax.text(0.55, -0.62, "?", ha="center", va="center", color=SARI, fontsize=16)
ax.set_xlim(-1.7, 1.7); ax.set_ylim(-1.7, 1.7)
kaydet(fig, __file__)
