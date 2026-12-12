import sys; sys.path.insert(0, "tools")
from cizim import *

# İki zar: 36 çıktı. B = toplam 8 (5 çıktı, sarı). A ∩ B = en az bir zar 6 ve toplam 8: (2, 6), (6, 2) (yeşil).
fig, ax = sekil(5.2, 5.0)
ax.set_xlim(-0.9, 6.2); ax.set_ylim(-0.2, 7.0); ax.set_aspect("equal"); ax.axis("off")
for i in range(1, 7):
    for j in range(1, 7):
        x0, y0 = i - 1, 6 - j
        renk, kenar = "white", CIZGI
        if i + j == 8: renk, kenar = SARI_ACIK, SARI
        if i + j == 8 and 6 in (i, j): renk, kenar = YESIL_ACIK, YESIL
        ax.add_patch(patches.Rectangle((x0 + 0.04, y0 + 0.04), 0.92, 0.92, facecolor=renk, edgecolor=kenar, lw=1.4))
        ax.text(x0 + 0.5, y0 + 0.5, f"{i},{j}", ha="center", va="center", fontsize=11, color=YAZI if i + j == 8 else SOLUK)
for k in range(1, 7):
    ax.text(k - 0.5, 6.25, str(k), ha="center", va="bottom", fontsize=12, color=MAVI, fontweight="bold")
    ax.text(-0.25, 6 - k + 0.5, str(k), ha="right", va="center", fontsize=12, color=MAVI, fontweight="bold")
ax.text(3.0, 6.75, "1. zar", ha="center", va="bottom", fontsize=12, color=MAVI)
ax.text(-0.75, 3.0, "2. zar", ha="center", va="center", fontsize=12, color=MAVI, rotation=90)
kaydet(fig, __file__)
