import sys; sys.path.insert(0, "tools")
from cizim import *

# Mısır'da hüküm süren devletler: ölçekli zaman şeridi (850-1550)
fig, ax = sekil(6.4, 2.5)
ax.set_xlim(830, 1560); ax.set_ylim(-1.5, 1.6); ax.axis("off")
devletler = [(868, 905, "Tolun-\noğulları", MAVI, MAVI_ACIK, 0.95),
             (935, 969, "İhşîdîler", MAVI, MAVI_ACIK, -0.55),
             (1174, 1250, "Eyyubiler", SARI, SARI_ACIK, 0.95),
             (1250, 1517, "Memlûklular", YESIL, YESIL_ACIK, 0.95)]
for bas, son, ad, renk, dolgu, y in devletler:
    ax.add_patch(patches.Rectangle((bas, 0), son - bas, 0.5, facecolor=dolgu, edgecolor=renk, lw=1.4))
    ax.text((bas + son) / 2, y, ad, ha="center", va="center", fontsize=10.5, color=renk, fontweight="bold")
ax.plot([850, 1550], [0, 0], color=SOLUK, lw=1)
for yil in (868, 969, 1174, 1250, 1517):
    ax.plot([yil, yil], [-0.08, 0], color=SOLUK, lw=1)
    ax.text(yil + (-6 if yil == 1174 else 0), -0.15, str(yil), ha="right" if yil == 1174 else "center", va="top", fontsize=9.5, color=YAZI)
ax.plot([1187, 1187], [0.5, -0.75], color=KIRMIZI, lw=1.2, ls=(0, (2, 2)))
ax.text(1187, -0.85, "1187 Hıttin Savaşı", ha="left", va="top", fontsize=9.5, color=KIRMIZI)
ax.text(1517, 0.95, "Yavuz\nSultan Selim", ha="center", va="center", fontsize=9.5, color=KIRMIZI)
ax.plot([1517, 1517], [0, 0.6], color=KIRMIZI, lw=1.6)
kaydet(fig, __file__)
