import sys; sys.path.insert(0, "tools")
from cizim import *

# Hristiyan felsefesinin iki dönemi (MS yüzyıllar) ve dönemlerin tanınmış düşünürleri
fig, ax = sekil(6.5, 3.6)
ax.set_xlim(1.3, 15.9); ax.set_ylim(-1.3, 3.9); ax.axis("off")

def bant(a, b, ad, alt, renk, dolgu):
    ax.add_patch(patches.FancyBboxPatch((a, 0.55), b - a, 0.9, boxstyle="round,pad=0.02",
                                        facecolor=dolgu, edgecolor=renk, lw=1.6))
    ax.text((a + b) / 2, 1.12, ad, ha="center", va="center", fontsize=12, fontweight="bold", color=renk)
    ax.text((a + b) / 2, 0.8, alt, ha="center", va="center", fontsize=9.5, color=YAZI)

bant(2, 8, "Patristik", "MS 2-8. yüzyıl", MAVI, MAVI_ACIK)
bant(8, 15, "Skolastik", "MS 8-15. yüzyıl", YESIL, YESIL_ACIK)

# düşünürler (yaşadıkları yüzyılın ortasına yakın)
for x, ad, renk, h in ((4.9, "Augustinus\n4-5. yy", MAVI, 1.95), (11.2, "Anselmus\n11. yy", YESIL, 1.95), (13.6, "Thomas Aquinas\n13. yy", YESIL, 2.85)):
    ax.plot([x, x], [1.5, h], color=renk, lw=1.3)
    ax.plot(x, h, "o", color=renk, markersize=6)
    ax.text(x, h + 0.15, ad, ha="center", va="bottom", fontsize=9.5, color=renk)

# yüzyıl ekseni
ax.annotate("", xy=(15.7, 0.1), xytext=(1.6, 0.1), arrowprops=dict(arrowstyle="-|>", color=SOLUK, lw=1.3))
for t in (2, 4, 6, 8, 10, 12, 14):
    ax.plot([t, t], [0.03, 0.17], color=SOLUK, lw=1)
    ax.text(t, -0.08, f"{t}. yy", ha="center", va="top", fontsize=9.5, color=SOLUK)
ax.text(8.5, -0.75, "MS yüzyıllar", ha="center", va="top", fontsize=9.5, color=SOLUK)
kaydet(fig, __file__)
