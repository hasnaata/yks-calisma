import sys; sys.path.insert(0, "tools")
from cizim import *

# 17-20. yüzyıl: 20. yüzyıl felsefesini hazırlayan olaylar
fig, ax = sekil(6.5, 3.9)
ax.set_xlim(1590, 1975); ax.set_ylim(-1.3, 4.3); ax.axis("off")

def bant(a, b, y, ad, renk, dolgu, xm=None):
    ax.add_patch(patches.FancyBboxPatch((a, y), b - a, 0.8, boxstyle="round,pad=0.02",
                                        facecolor=dolgu, edgecolor=renk, lw=1.6))
    ax.text(xm or (a + b) / 2, y + 0.4, ad, ha="center", va="center", fontsize=9.5, fontweight="bold", color=renk)

bant(1602, 1698, 0.35, "Bilimsel devrim\n(17. yy)", MAVI, MAVI_ACIK)
bant(1760, 1900, 0.35, "Sanayi Devrimi", SARI, SARI_ACIK, 1845)

for x, ad, renk, h, tx, ha in ((1789, "Fransız\nİhtilali\n1789", KIRMIZI, 1.55, 1789, "center"),
                               (1916, "I. Dünya\nSavaşı\n1914-1918", KIRMIZI, 1.55, 1926, "right"),
                               (1942, "II. Dünya\nSavaşı\n1939-1945", KIRMIZI, 2.75, 1942, "center")):
    ax.plot([x, x], [0.12, h], color=renk, lw=1.3)
    ax.plot(x, h, "o", color=renk, markersize=6)
    ax.text(tx, h + 0.12, ad, ha=ha, va="bottom", fontsize=9.5, color=renk)

ax.annotate("", xy=(1972, 0.1), xytext=(1595, 0.1), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
for t in range(1600, 1975, 50):
    ax.plot([t, t], [0.03, 0.17], color=SOLUK, lw=1)
    ax.text(t, -0.08, str(t), ha="center", va="top", fontsize=9.5, color=SOLUK)
ax.text(1780, -0.75, "Yıllar", ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
