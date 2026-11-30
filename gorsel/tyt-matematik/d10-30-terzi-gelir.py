import sys; sys.path.insert(0, "tools")
from cizim import *

fig, ax = sekil(5, 5)
acilar = [150, 90, 72, 48]
adlar = ["Dikiş", "Tadilat", "Kumaş satışı", "Ütü"]
renkler = [MAVI_ACIK, YESIL_ACIK, SARI_ACIK, KIRMIZI_ACIK]
kenar = [MAVI, YESIL, SARI, KIRMIZI]
bas = 90
for a, ad, r, k in zip(acilar, adlar, renkler, kenar):
    ax.add_patch(patches.Wedge((0, 0), 1, bas - a, bas, facecolor=r, edgecolor=k, lw=1.6))
    orta = np.radians(bas - a / 2)
    ax.text(0.58 * np.cos(orta), 0.58 * np.sin(orta), f"{ad}\n{a}°", ha="center", va="center", fontsize=12, color=YAZI)
    bas -= a
ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); ax.set_aspect("equal"); ax.axis("off")
kaydet(fig, __file__)
