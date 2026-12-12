import sys; sys.path.insert(0, "tools")
from cizim import *

# Edebî akımların Avrupa'da etkili olduğu yaklaşık dönemler (ölçekli zaman şeridi)
akimlar = [
    ("Klasisizm", 1630, 1700, MAVI, MAVI_ACIK),
    ("Romantizm", 1770, 1850, KIRMIZI, KIRMIZI_ACIK),
    ("Realizm", 1850, 1890, YESIL, YESIL_ACIK),
    ("Natüralizm", 1865, 1900, YESIL, YESIL_ACIK),
    ("Parnasizm", 1860, 1890, SARI, SARI_ACIK),
    ("Sembolizm", 1880, 1910, SARI, SARI_ACIK),
    ("Sürrealizm", 1920, 1960, MAVI, MAVI_ACIK),
]
fig, ax = sekil(6.4, 3.6)
n = len(akimlar)
for i, (ad, a, b, renk, acik) in enumerate(akimlar):
    y = n - 1 - i
    ax.add_patch(patches.Rectangle((a, y - 0.3), b - a, 0.6, facecolor=acik, edgecolor=renk, lw=1.4))
ax.set_yticks(range(n)); ax.set_yticklabels([a[0] for a in reversed(akimlar)], fontsize=11, color=YAZI)
ax.set_xlim(1600, 1975); ax.set_ylim(-0.7, n - 0.3)
ax.set_xticks([1600, 1700, 1800, 1900])
ax.set_xticklabels(["1600", "1700", "1800", "1900"], fontsize=10)
for x in (1700, 1800, 1900):
    ax.axvline(x, color=CIZGI, lw=0.8, zorder=0)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
for x, yz in ((1650, "17. yy"), (1750, "18. yy"), (1850, "19. yy"), (1937, "20. yy")):
    ax.text(x, n - 0.35, yz, ha="center", va="bottom", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
