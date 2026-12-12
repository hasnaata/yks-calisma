import sys; sys.path.insert(0, "tools")
from cizim import *

# Dünya edebiyatında romanın yüzyıllara göre gelişimi (ölçekli zaman şeridi)
fig, ax = sekil(6.4, 3.0)
ax.set_xlim(1595, 2005); ax.set_ylim(-3.2, 1.6); ax.axis("off")
renkler = [(1600, MAVI), (1700, YESIL), (1800, SARI), (1900, KIRMIZI)]
for bas, r in renkler:
    ax.add_patch(patches.Rectangle((bas + 1, -0.2), 98, 0.4, color=r, lw=0))
ust = [(1650, "XVII.", "Don Kişot\nilk roman\n(1605)"),
       (1750, "XVIII.", "Robinson\nCrusoe,\nCandide"),
       (1850, "XIX.", "romantizm,\nrealizm,\nnatüralizm"),
       (1950, "XX.", "modern ve\npostmodern\nroman")]
for (x, ad, alt), (_, r) in zip(ust, renkler):
    ax.text(x, 0.45, ad + " yüzyıl", ha="center", va="bottom", fontsize=10.5, color=r, fontweight="bold")
    ax.text(x, -0.45, alt, ha="center", va="top", fontsize=10, color=YAZI, linespacing=1.3)
kaydet(fig, __file__)
