import sys; sys.path.insert(0, "tools")
from cizim import *

# İki zar: A = birinci zar çift (sütunlar 2, 4, 6), B = ikinci zar 5 ya da 6 (satırlar 5, 6)
fig, ax = sekil(5.2, 5.2)
ax.set_aspect("equal"); ax.axis("off")
for i in range(1, 7):          # birinci zar (sütun)
    for j in range(1, 7):      # ikinci zar (satır)
        a = i % 2 == 0; b = j >= 5
        if a and b: renk, kenar = YESIL_ACIK, YESIL
        elif a: renk, kenar = MAVI_ACIK, MAVI
        elif b: renk, kenar = SARI_ACIK, SARI
        else: renk, kenar = "white", CIZGI
        ax.add_patch(patches.Rectangle((i - 0.5, j - 0.5), 1, 1, facecolor=renk, edgecolor=CIZGI, lw=1))
        if a and b: ax.text(i, j, "✓", ha="center", va="center", color=YESIL, fontsize=15, fontweight="bold")
for k in range(1, 7):
    ax.text(k, 0.2, str(k), ha="center", va="center", color=YAZI)
    ax.text(0.2, k, str(k), ha="center", va="center", color=YAZI)
ax.text(3.5, -0.35, "Birinci zar", ha="center", va="center", color=SOLUK)
ax.text(-0.45, 3.5, "İkinci zar", ha="center", va="center", rotation=90, color=SOLUK)
ax.text(3.5, 7.0, "Mavi sütunlar: A (birinci zar çift), 18 sonuç", ha="center", color=MAVI, fontsize=12)
ax.text(3.5, 7.5, "Sarı satırlar: B (ikinci zar 5 ya da 6), 12 sonuç", ha="center", color=SARI, fontsize=12)
ax.set_xlim(-0.8, 6.7); ax.set_ylim(-0.7, 7.9)
kaydet(fig, __file__)
