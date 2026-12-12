import sys; sys.path.insert(0, "tools")
from cizim import *

# Terkibibent ve terciibentte vasıta beyti: değişir mi, aynen tekrar mı eder?
fig, ax = sekil(6.4, 3.9)
ax.set_xlim(0, 12.8); ax.set_ylim(-0.5, 7.4); ax.axis("off")

def sutun(x0, baslik, vasitalar, renkler):
    ax.text(x0 + 2.6, 7.0, baslik, ha="center", va="center", fontsize=13, fontweight="bold", color=YAZI)
    for i, (v, (renk, acik)) in enumerate(zip(vasitalar, renkler)):
        y = 4.6 - i * 2.2
        ax.add_patch(patches.Rectangle((x0, y), 5.2, 1.4, facecolor="#f4f4f2", edgecolor=CIZGI, lw=1))
        ax.text(x0 + 2.6, y + 0.7, f"{i + 1}. bent: 5-10 beyit", ha="center", va="center", fontsize=10.5, color=SOLUK)
        ax.add_patch(patches.Rectangle((x0, y - 0.55), 5.2, 0.55, facecolor=acik, edgecolor=renk, lw=1.5))
        ax.text(x0 + 2.6, y - 0.275, f"vasıta beyti: {v}", ha="center", va="center", fontsize=11, color=renk, fontweight="bold")

sutun(0.1, "Terkibibent", ["bb", "dd", "ff"], [(MAVI, MAVI_ACIK), (YESIL, YESIL_ACIK), (SARI, SARI_ACIK)])
sutun(7.4, "Terciibent", ["bb", "bb", "bb"], [(KIRMIZI, KIRMIZI_ACIK)] * 3)
kaydet(fig, __file__)
