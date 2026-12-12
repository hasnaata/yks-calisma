import sys; sys.path.insert(0, "tools")
from cizim import *

# 4 ile 24 arasına 4 terim: 5 aralık, d = (24 − 4)/5 = 4 → 4, 8, 12, 16, 20, 24
fig, ax = sekil(6, 2.2)
sayi_dogrusu(ax, 2, 26, isaretler=[4, 8, 12, 16, 20, 24])
ax.set_ylim(-1.0, 1.25)
for t in (4, 24): nokta(ax, t, 0, renk=MAVI)
for t in (8, 12, 16, 20): nokta(ax, t, 0, renk=YESIL)
for t in range(4, 24, 4):
    ax.add_patch(patches.Arc((t + 2, 0.05), 3.8, 1.2, theta1=10, theta2=170, color=SARI, lw=1.5))
    ax.text(t + 2, 0.72, "+4", ha="center", fontsize=12, color=SARI)
ax.text(14, -0.95, "4 yeni terim (yeşil), 5 eşit aralık", ha="center", fontsize=12, color=YAZI)
kaydet(fig, __file__)
