import sys; sys.path.insert(0, "tools")
from cizim import *

# Aristo: dört özellik köşelerde, her element iki özelliğin arasında
fig, ax = sekil(5.2, 5.2)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.1, 3.1)
oz = {"Sıcak": (0, 2.2), "Kuru": (2.2, 0), "Soğuk": (0, -2.2), "Islak": (-2.2, 0)}
kose = ["Sıcak", "Kuru", "Soğuk", "Islak", "Sıcak"]
for a, b in zip(kose, kose[1:]):
    ax.plot([oz[a][0], oz[b][0]], [oz[a][1], oz[b][1]], color=SOLUK, lw=1.5)
for ad, (x, y) in oz.items():
    ax.add_patch(patches.Circle((x, y), 0.55, facecolor="white", edgecolor=YAZI, lw=1.3, zorder=3))
    ax.text(x, y, ad, ha="center", va="center", fontsize=11.5, zorder=4)
el = [("Ateş", "Sıcak", "Kuru", KIRMIZI, KIRMIZI_ACIK), ("Toprak", "Kuru", "Soğuk", SARI, SARI_ACIK),
      ("Su", "Soğuk", "Islak", MAVI, MAVI_ACIK), ("Hava", "Islak", "Sıcak", YESIL, YESIL_ACIK)]
for ad, a, b, r, ra in el:
    mx, my = (oz[a][0] + oz[b][0]) / 2, (oz[a][1] + oz[b][1]) / 2
    ax.text(mx * 1.55, my * 1.55, ad, ha="center", va="center", fontsize=13.5, fontweight="bold", color=r,
            bbox=dict(boxstyle="round,pad=0.35", facecolor=ra, edgecolor=r))
kaydet(fig, __file__)
